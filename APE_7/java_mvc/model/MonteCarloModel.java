package model;

/**
 * Modelo puro del experimento de Monte Carlo para estimar π.
 *
 * <p>Se generan N puntos aleatorios en el cuadrado unitario [0,1]² y se cuenta
 * cuántos caen dentro del cuarto de círculo x² + y² ≤ 1. La estimación es
 * π ≈ 4 · (aciertos / N). Se replica el mismo LCG que en Python para que los
 * resultados sean comparables.</p>
 */
public class MonteCarloModel {

    public static final double PI_REAL = Math.PI;

    private final long semilla;
    private final boolean usarSemilla;

    public MonteCarloModel(long semilla) {
        this.semilla = semilla;
        this.usarSemilla = true;
    }

    public MonteCarloModel() {
        this.semilla = System.nanoTime();
        this.usarSemilla = false;
    }

    /**
     * Genera N puntos en [0,1]² y estima π con 4 · aciertos / N.
     */
    public Resultado simular(int n) {
        if (n <= 0) {
            throw new IllegalArgumentException("El tamaño de muestra N debe ser positivo.");
        }

        // Se reinicia el generador con la semilla para repetir la misma secuencia.
        LCG rng = new LCG(usarSemilla ? semilla : System.nanoTime());

        long inicio = System.nanoTime();
        int dentro = 0;
        for (int i = 0; i < n; i++) {
            double x = rng.siguienteDouble();
            double y = rng.siguienteDouble();
            if (x * x + y * y <= 1.0) {
                dentro++;
            }
        }
        long fin = System.nanoTime();

        double piEstimado = 4.0 * dentro / n;
        double tiempoMs = (fin - inicio) / 1_000_000.0;

        return new Resultado(
                n,
                dentro,
                piEstimado,
                PI_REAL,
                Math.abs(PI_REAL - piEstimado),
                tiempoMs
        );
    }

    public long getSemilla() {
        return semilla;
    }

    public boolean isUsarSemilla() {
        return usarSemilla;
    }

    /**
     * Resultado inmutable de una simulación.
     */
    public static final class Resultado {
        private final int n;
        private final int dentro;
        private final double piEstimado;
        private final double valorReal;
        private final double errorAbsoluto;
        private final double tiempoMs;

        public Resultado(int n, int dentro, double piEstimado,
                         double valorReal, double errorAbsoluto, double tiempoMs) {
            this.n = n;
            this.dentro = dentro;
            this.piEstimado = piEstimado;
            this.valorReal = valorReal;
            this.errorAbsoluto = errorAbsoluto;
            this.tiempoMs = tiempoMs;
        }

        public int getN() {
            return n;
        }

        public int getDentro() {
            return dentro;
        }

        public double getPiEstimado() {
            return piEstimado;
        }

        public double getValorReal() {
            return valorReal;
        }

        public double getErrorAbsoluto() {
            return errorAbsoluto;
        }

        public double getTiempoMs() {
            return tiempoMs;
        }
    }
}
