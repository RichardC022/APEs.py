import java.util.Arrays;
import java.util.Locale;

/**
 * Estima pi por Monte Carlo usando el LCG del proyecto.
 * Mide unicamente el ciclo de generacion y calculo (sin arranque JVM/IO).
 *
 * Salida CSV: N;pi_estimado;tiempo_ms
 */
public class MonteCarloPi {
    private static final long A = 1664525L;
    private static final long C = 1013904223L;
    private static final long M = 1L << 32; // 2^32
    private static final long SEMILLA = 12345L;

    static class Resultado {
        final int n;
        final double pi;
        final double tiempoMs;

        Resultado(int n, double pi, double tiempoMs) {
            this.n = n;
            this.pi = pi;
            this.tiempoMs = tiempoMs;
        }
    }

    static Resultado estimarPi(int n) {
        long x = SEMILLA % M;
        long dentro = 0;

        long inicio = System.nanoTime();
        for (int i = 0; i < n; i++) {
            x = (A * x + C) % M;
            double u = (double) x / (double) M;
            x = (A * x + C) % M;
            double v = (double) x / (double) M;
            if (u * u + v * v <= 1.0) {
                dentro++;
            }
        }
        long fin = System.nanoTime();

        double pi = 4.0 * (double) dentro / (double) n;
        double ms = (fin - inicio) / 1_000_000.0;
        return new Resultado(n, pi, ms);
    }

    public static void main(String[] args) {
        int[] tamanos = {1000, 10000, 100000, 1000000};

        // Calentamiento JIT (no se reporta).
        estimarPi(10000);

        for (int n : tamanos) {
            // Mediana de 3 corridas para estabilizar tiempo; el pi es determinista.
            Resultado r1 = estimarPi(n);
            Resultado r2 = estimarPi(n);
            Resultado r3 = estimarPi(n);
            double[] tiempos = {r1.tiempoMs, r2.tiempoMs, r3.tiempoMs};
            Arrays.sort(tiempos);
            double mediana = tiempos[1];
            System.out.printf(Locale.US, "%d;%.12f;%.6f%n", n, r1.pi, mediana);
        }
    }
}
