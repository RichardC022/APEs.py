package model;

/**
 * DTO inmutable con la comparación estadística de una tasa λ.
 *
 * @param lambda tasa de la distribución exponencial
 * @param valores muestra generada mediante transformada inversa
 * @param mediaExperimental media observada en la muestra
 * @param varianzaExperimental varianza muestral (ddof = 1)
 * @param mediaTeorica valor teórico 1 / λ
 * @param varianzaTeorica valor teórico 1 / λ²
 * @param errorMediaPct error porcentual absoluto de la media
 * @param errorVarianzaPct error porcentual absoluto de la varianza
 */
public record ResultadoEstadistico(
        double lambda,
        double[] valores,
        double mediaExperimental,
        double varianzaExperimental,
        double mediaTeorica,
        double varianzaTeorica,
        double errorMediaPct,
        double errorVarianzaPct) {

    /** Realiza una copia defensiva de la muestra al construir el registro. */
    public ResultadoEstadistico {
        valores = valores.clone();
    }

    /** Devuelve una copia de la muestra para preservar la inmutabilidad. */
    @Override
    public double[] valores() {
        return valores.clone();
    }
}
