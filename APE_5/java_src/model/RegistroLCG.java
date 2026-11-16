package model;

/**
 * Una observación de la secuencia: índice n, entero X(n) y normalizado U(n).
 */
public class RegistroLCG {
    private final int n;
    private final long x;
    private final double u;

    public RegistroLCG(int n, long x, double u) {
        this.n = n;
        this.x = x;
        this.u = u;
    }

    public int getN() {
        return n;
    }

    public long getX() {
        return x;
    }

    public double getU() {
        return u;
    }

    public String toCSV() {
        // Double.toString conserva todos los dígitos significativos.
        return n + "," + x + "," + Double.toString(u);
    }
}
