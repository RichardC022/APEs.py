package model;

/**
 * DTO inmutable con las métricas de la muestra uniforme U(0, 1).
 *
 * @param n tamaño de la muestra
 * @param mediaExperimental media observada
 * @param varianzaExperimental varianza muestral (ddof = 1)
 * @param mediaTeorica valor teórico 1 / 2
 * @param varianzaTeorica valor teórico 1 / 12
 * @param errorMediaPct error porcentual absoluto de la media
 * @param errorVarianzaPct error porcentual absoluto de la varianza
 */
public record ResumenUniforme(
        int n,
        double mediaExperimental,
        double varianzaExperimental,
        double mediaTeorica,
        double varianzaTeorica,
        double errorMediaPct,
        double errorVarianzaPct) {
}
