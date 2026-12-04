package view;

import java.util.List;
import java.util.Locale;

import model.ResumenUniforme;
import model.ResultadoEstadistico;

/**
 * Vista de consola: sola formatea y muestra datos ya calculados por el modelo.
 */
public class ConsolaView {

    private static final String SEPARADOR = "-".repeat(96);

    /**
     * Imprime el rótulo de uno de los cinco experimentos.
     *
     * @param numero número de experimento
     * @param titulo descripción del experimento
     */
    public void mostrarEncabezado(int numero, String titulo) {
        System.out.println();
        System.out.printf("=== Experimento %d: %s ===%n", numero, titulo);
    }

    /**
     * Muestra los primeros diez uniformes y la tabla de sus estadísticos.
     *
     * @param uniformes muestra completa de U
     * @param resumen estadísticos ya calculados por el modelo
     * @param semilla semilla utilizada en la generación
     */
    public void mostrarUniformes(
            double[] uniformes, ResumenUniforme resumen, long semilla) {
        System.out.printf(Locale.US, "N = %,d | semilla = %d%n", resumen.n(), semilla);
        mostrarPrimeros(uniformes, "U");
        System.out.println("\nEstadísticos de la muestra uniforme U(0, 1):");
        System.out.printf(Locale.US, "%20s | %14s | %14s | %14s%n",
                "Estadístico", "Experimental", "Teórico", "Error (%)");
        System.out.println(SEPARADOR);
        System.out.printf(Locale.US, "%20s | %14.8f | %14.8f | %14.6f%n",
                "Media", resumen.mediaExperimental(), resumen.mediaTeorica(),
                resumen.errorMediaPct());
        System.out.printf(Locale.US, "%20s | %14.8f | %14.8f | %14.6f%n",
                "Varianza muestral", resumen.varianzaExperimental(),
                resumen.varianzaTeorica(), resumen.errorVarianzaPct());
    }

    /**
     * Muestra los primeros diez exponenciales de una tasa.
     *
     * @param resultado DTO ya calculado por el modelo
     */
    public void mostrarResultadoTasa(ResultadoEstadistico resultado) {
        mostrarPrimeros(resultado.valores(),
                String.format(Locale.US, "X (λ = %.1f)", resultado.lambda()));
        System.out.printf(Locale.US,
                "λ = %.1f | media exp. = %.6f | media teórica = %.6f | "
                        + "error media = %.4f%%%n",
                resultado.lambda(), resultado.mediaExperimental(),
                resultado.mediaTeorica(), resultado.errorMediaPct());
        System.out.printf(Locale.US,
                "          var. exp. = %.6f | var. teórica = %.6f | "
                        + "error var. = %.4f%%%n",
                resultado.varianzaExperimental(), resultado.varianzaTeorica(),
                resultado.errorVarianzaPct());
    }

    /**
     * Imprime la tabla alineada que compara los resultados de las tres tasas.
     *
     * @param resultados lista de DTOs, uno por tasa λ
     */
    public void mostrarTablaComparativa(List<ResultadoEstadistico> resultados) {
        System.out.println("\nComparación de las tres tasas "
                + "(valores teóricos y experimentales):");
        System.out.println(SEPARADOR);
        System.out.printf(Locale.US,
                "%6s | %12s | %12s | %13s | %13s | %13s | %13s%n",
                "λ", "Media exp.", "Media teó.", "Err. media %",
                "Var. exp.", "Var. teó.", "Err. var %");
        System.out.println(SEPARADOR);
        for (ResultadoEstadistico r : resultados) {
            System.out.printf(Locale.US,
                    "%6.1f | %12.6f | %12.6f | %13.6f | %13.6f | "
                            + "%13.6f | %13.6f%n",
                    r.lambda(), r.mediaExperimental(), r.mediaTeorica(),
                    r.errorMediaPct(), r.varianzaExperimental(),
                    r.varianzaTeorica(), r.errorVarianzaPct());
        }
        System.out.println(SEPARADOR);
    }

    /**
     * Dibuja en consola el histograma ASCII de una distribución exponencial.
     *
     * @param conteos número de observaciones por clase (calculado por el modelo)
     * @param clases número de intervalos
     * @param maximo extremo superior del rango visualizado
     * @param lambda tasa de la distribución
     */
    public void mostrarHistogramaAscii(
            int[] conteos, int clases, double maximo, double lambda) {
        int mayor = 0;
        for (int conteo : conteos) {
            mayor = Math.max(mayor, conteo);
        }
        final int anchura = 40;
        System.out.printf(Locale.US,
                "\nHistograma ASCII de X para λ = %.1f (rango [0, %.2f)):%n",
                lambda, maximo);
        for (int i = 0; i < clases; i++) {
            double inicio = maximo * i / clases;
            double fin = maximo * (i + 1) / clases;
            int barras = mayor == 0
                    ? 0 : (int) Math.round((double) conteos[i] / mayor * anchura);
            System.out.printf(Locale.US, "[%5.2f, %5.2f) %5d |%s%n",
                    inicio, fin, conteos[i], "#".repeat(barras));
        }
    }

    /** Imprime los primeros diez valores de una muestra con su etiqueta. */
    private void mostrarPrimeros(double[] valores, String nombre) {
        System.out.printf("Primeros 10 valores generados (%s):%n", nombre);
        int cantidad = Math.min(10, valores.length);
        for (int i = 0; i < cantidad; i++) {
            System.out.printf(Locale.US, "  %s[%2d] = %.10f%n",
                    nombre, i + 1, valores[i]);
        }
    }
}
