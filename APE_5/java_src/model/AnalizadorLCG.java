package model;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** Análisis de período, Hull-Dobell y estadísticas de la secuencia. */
public final class AnalizadorLCG {
    private AnalizadorLCG() {
    }

    public static long mcd(long a, long b) {
        a = Math.abs(a);
        b = Math.abs(b);
        while (b != 0) {
            long temporal = a % b;
            a = b;
            b = temporal;
        }
        return a;
    }

    public static List<Long> factoresPrimos(long n) {
        List<Long> factores = new ArrayList<>();
        long valor = n;
        long divisor = 2;

        while (divisor * divisor <= valor) {
            if (valor % divisor == 0) {
                factores.add(divisor);
                while (valor % divisor == 0) {
                    valor /= divisor;
                }
            }
            divisor += (divisor == 2) ? 1 : 2;
        }
        if (valor > 1) {
            factores.add(valor);
        }
        return factores;
    }

    public static ResultadoHullDobell verificarHullDobell(GeneradorLCG generador) {
        long a = generador.getA();
        long c = generador.getC();
        long m = generador.getM();

        List<Long> primos = factoresPrimos(m);
        long mcdCM = mcd(c, m);
        boolean coprimos = mcdCM == 1;

        boolean divisibleFactores = true;
        for (long primo : primos) {
            if ((a - 1) % primo != 0) {
                divisibleFactores = false;
                break;
            }
        }

        boolean condicionMultiplo4 = (m % 4 != 0) || ((a - 1) % 4 == 0);
        boolean periodoCompleto = coprimos && divisibleFactores && condicionMultiplo4;

        return new ResultadoHullDobell(mcdCM, primos, coprimos,
                divisibleFactores, condicionMultiplo4, periodoCompleto);
    }

    /** Devuelve {primeraPosicion, segundaPosicion} o null si no hay repetición. */
    public static int[] detectarRepeticion(List<RegistroLCG> registros) {
        Map<Long, Integer> vistos = new HashMap<>();
        for (RegistroLCG registro : registros) {
            Integer anterior = vistos.putIfAbsent(registro.getX(), registro.getN());
            if (anterior != null) {
                return new int[] { anterior, registro.getN() };
            }
        }
        return null;
    }

    public static ResumenEstadistico resumen(List<RegistroLCG> registros, int bins) {
        if (bins <= 0) {
            throw new IllegalArgumentException("La cantidad de bins debe ser positiva.");
        }

        int n = registros.size();
        if (n == 0) {
            return new ResumenEstadistico(0, 0.0, 0.0, 0.0, 0.0, 0.0,
                    new int[bins], 0.0, Math.max(bins - 1, 0), 0.0, false);
        }

        double suma = 0.0;
        double minimo = 1.0;
        double maximo = 0.0;
        for (RegistroLCG registro : registros) {
            double u = registro.getU();
            suma += u;
            minimo = Math.min(minimo, u);
            maximo = Math.max(maximo, u);
        }

        double media = suma / n;
        double sumaVarianza = 0.0;
        for (RegistroLCG registro : registros) {
            double diferencia = registro.getU() - media;
            sumaVarianza += diferencia * diferencia;
        }
        double varianza = (n > 1) ? sumaVarianza / (n - 1) : 0.0;

        int[] conteos = new int[bins];
        for (RegistroLCG registro : registros) {
            int indice = (int) (registro.getU() * bins);
            if (indice >= bins) {
                indice = bins - 1;
            }
            if (indice < 0) {
                indice = 0;
            }
            conteos[indice]++;
        }

        double esperado = (double) n / bins;
        double chi2 = 0.0;
        for (int conteo : conteos) {
            double diferencia = conteo - esperado;
            chi2 += (diferencia * diferencia) / esperado;
        }

        int gl = bins - 1;
        double critico = (gl > 0) ? chi2Critico(gl) : 0.0;
        boolean pasa = chi2 < critico;

        return new ResumenEstadistico(n, media, varianza, Math.sqrt(varianza),
                minimo, maximo, conteos, chi2, gl, critico, pasa);
    }

    /** Aproximación de Wilson-Hilferty para el valor crítico chi² (alpha=0.05). */
    private static double chi2Critico(int gl) {
        double z = 1.6448536269514722;
        double base = 1.0 - 2.0 / (9.0 * gl)
                + z * Math.sqrt(2.0 / (9.0 * gl));
        return gl * Math.pow(base, 3);
    }
}
