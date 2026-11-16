import java.util.Arrays;
import java.util.Locale;

/**
 * Implementacion en Java del LCG y de las pruebas Chi-cuadrado y
 * Kolmogorov-Smirnov, junto con un benchmark de rendimiento.
 *
 * Uso:
 *   java ValidacionLCG            -> tabla de benchmark N = 1e3 ... 1e6
 *   java ValidacionLCG 10000      -> una fila CSV para N indicado
 */
public class ValidacionLCG {

    private static final long A = 1664525L;
    private static final long C = 1013904223L;
    private static final long M = 1L << 32;
    private static final long SEMILLA = 12345L;
    private static final int K = 10;
    private static final double ALFA = 0.05;

    public static void main(String[] args) {
        if (args.length > 0) {
            ejecutarIndividual(Integer.parseInt(args[0]));
            return;
        }
        ejecutarBenchmark();
    }

    private static void ejecutarIndividual(int n) {
        long inicio = System.nanoTime();
        double[] u = generar(n, A, C, M, SEMILLA);
        double chi2 = chiCuadrado(u, K);
        double d = estadisticoKS(u);
        long fin = System.nanoTime();

        double pChi = gammq((K - 1) / 2.0, chi2 / 2.0);
        double pKs = pValorKS(d, n);
        String decision = decisionConjunta(pChi, pKs);

        System.out.printf(Locale.US, "%d;%.4f;%.6f;%.6f;%s%n",
                n, (fin - inicio) / 1e6, chi2, d, decision);
    }

    private static void ejecutarBenchmark() {
        int[] tamanos = {1000, 10000, 100000, 1000000};

        // Calentamiento para reducir el efecto del JIT.
        double[] calentamiento = generar(10000, A, C, M, SEMILLA);
        chiCuadrado(calentamiento, K);
        estadisticoKS(calentamiento);

        System.out.println("N;tiempo_ms;chi2;ks;decision");
        for (int n : tamanos) {
            double[] tiempos = new double[3];
            double chi2 = 0.0;
            double d = 0.0;

            for (int rep = 0; rep < tiempos.length; rep++) {
                long inicio = System.nanoTime();
                double[] u = generar(n, A, C, M, SEMILLA);
                chi2 = chiCuadrado(u, K);
                d = estadisticoKS(u);
                long fin = System.nanoTime();

                tiempos[rep] = (fin - inicio) / 1e6;
            }

            // Se reporta la mediana para reducir el ruido de medicion.
            Arrays.sort(tiempos);
            double tiempoMs = tiempos[tiempos.length / 2];

            double pChi = gammq((K - 1) / 2.0, chi2 / 2.0);
            double pKs = pValorKS(d, n);
            String decision = decisionConjunta(pChi, pKs);

            System.out.printf(Locale.US, "%d;%.4f;%.6f;%.6f;%s%n",
                    n, tiempoMs, chi2, d, decision);
        }
    }

    private static String decisionConjunta(double pChi, double pKs) {
        return (pChi >= ALFA && pKs >= ALFA)
                ? "No se rechaza H0" : "Se rechaza H0";
    }

    private static double[] generar(int n, long a, long c, long m, long semilla) {
        double[] u = new double[n];
        long x = semilla % m;

        for (int i = 0; i < n; i++) {
            // El producto cabe en long para los parametros utilizados.
            x = (a * x + c) % m;
            u[i] = (double) x / m;
        }
        return u;
    }

    private static double chiCuadrado(double[] u, int k) {
        long[] observadas = new long[k];

        for (double valor : u) {
            int indice = (int) (valor * k);
            if (indice >= k) indice = k - 1;
            if (indice < 0) indice = 0;
            observadas[indice]++;
        }

        double esperada = (double) u.length / k;
        double chi2 = 0.0;
        for (long o : observadas) {
            double diferencia = o - esperada;
            chi2 += diferencia * diferencia / esperada;
        }
        return chi2;
    }

    private static double estadisticoKS(double[] u) {
        double[] x = u.clone();
        Arrays.sort(x);
        int n = x.length;
        double dMax = 0.0;

        for (int i = 0; i < n; i++) {
            double fn = (i + 1.0) / n;
            double dMas = fn - x[i];
            double dMenos = x[i] - (double) i / n;

            if (dMas > dMax) dMax = dMas;
            if (dMenos > dMax) dMax = dMenos;
        }
        return dMax;
    }

    private static double pValorKS(double d, int n) {
        double raizN = Math.sqrt(n);
        double lambda = (raizN + 0.12 + 0.11 / raizN) * d;
        double suma = 0.0;

        for (int j = 1; j <= 100; j++) {
            double signo = (j % 2 == 1) ? 1.0 : -1.0;
            double termino = 2.0 * signo
                    * Math.exp(-2.0 * j * j * lambda * lambda);
            suma += termino;
            if (Math.abs(termino) < 1e-14) break;
        }
        return Math.max(0.0, Math.min(1.0, suma));
    }

    // Gamma incompleta regularizada Q(a,x) = 1 - P(a,x), usada por Chi2.
    private static double gammq(double a, double x) {
        if (x < a + 1.0) {
            return 1.0 - gser(a, x);
        }
        return gcf(a, x);
    }

    private static double gser(double a, double x) {
        final double EPS = 3e-14;
        final int ITMAX = 1000;
        double ap = a;
        double suma = 1.0 / a;
        double delta = suma;

        for (int n = 1; n <= ITMAX; n++) {
            ap += 1.0;
            delta *= x / ap;
            suma += delta;
            if (Math.abs(delta) < Math.abs(suma) * EPS) break;
        }
        return suma * Math.exp(-x + a * Math.log(x) - gammln(a));
    }

    private static double gcf(double a, double x) {
        final double EPS = 3e-14;
        final double FPMIN = 1e-300;
        final int ITMAX = 1000;

        double b = x + 1.0 - a;
        double c = 1.0 / FPMIN;
        double d = 1.0 / b;
        double h = d;

        for (int i = 1; i <= ITMAX; i++) {
            double an = -i * (i - a);
            b += 2.0;
            d = an * d + b;
            if (Math.abs(d) < FPMIN) d = FPMIN;
            c = b + an / c;
            if (Math.abs(c) < FPMIN) c = FPMIN;
            d = 1.0 / d;
            double delta = d * c;
            h *= delta;
            if (Math.abs(delta - 1.0) < EPS) break;
        }
        return Math.exp(-x + a * Math.log(x) - gammln(a)) * h;
    }

    private static double gammln(double xx) {
        double[] cof = {
            76.18009172947146, -86.50532032941677, 24.01409824083091,
            -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5
        };
        double x = xx;
        double y = xx;
        double tmp = x + 5.5;
        tmp -= (x + 0.5) * Math.log(tmp);
        double ser = 1.000000000190015;

        for (int j = 0; j < 6; j++) {
            ser += cof[j] / ++y;
        }
        return -tmp + Math.log(2.5066282746310005 * ser / x);
    }
}
