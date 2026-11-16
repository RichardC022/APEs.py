package model;

/** Resumen descriptivo y prueba chi-cuadrado de uniformidad. */
public class ResumenEstadistico {
    private final int n;
    private final double media;
    private final double varianza;
    private final double desviacion;
    private final double minimo;
    private final double maximo;
    private final int[] conteos;
    private final double chi2;
    private final int gl;
    private final double valorCritico;
    private final boolean pasaUniformidad;

    public ResumenEstadistico(int n, double media, double varianza,
            double desviacion, double minimo, double maximo, int[] conteos,
            double chi2, int gl, double valorCritico, boolean pasaUniformidad) {
        this.n = n;
        this.media = media;
        this.varianza = varianza;
        this.desviacion = desviacion;
        this.minimo = minimo;
        this.maximo = maximo;
        this.conteos = conteos;
        this.chi2 = chi2;
        this.gl = gl;
        this.valorCritico = valorCritico;
        this.pasaUniformidad = pasaUniformidad;
    }

    public int getN() {
        return n;
    }

    public double getMedia() {
        return media;
    }

    public double getVarianza() {
        return varianza;
    }

    public double getDesviacion() {
        return desviacion;
    }

    public double getMinimo() {
        return minimo;
    }

    public double getMaximo() {
        return maximo;
    }

    public int[] getConteos() {
        return conteos;
    }

    public double getChi2() {
        return chi2;
    }

    public int getGl() {
        return gl;
    }

    public double getValorCritico() {
        return valorCritico;
    }

    public boolean isPasaUniformidad() {
        return pasaUniformidad;
    }
}
