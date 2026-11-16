package model;

import java.util.ArrayList;
import java.util.List;

/**
 * Generador Congruencial Lineal.
 *
 * X(n+1) = (a * X(n) + c) mod m
 * U(n)   = X(n) / m
 *
 * La observación n = 0 corresponde a la semilla X(0).
 */
public class GeneradorLCG {
    public static final long A = 1664525L;
    public static final long C = 1013904223L;
    public static final long M = 1L << 32; // 2^32 = 4294967296
    public static final long SEMILLA_POR_DEFECTO = 12345L;

    private final long a;
    private final long c;
    private final long m;
    private final long semilla;
    private long estado;

    public GeneradorLCG(long semilla) {
        this(semilla, A, C, M);
    }

    public GeneradorLCG(long semilla, long a, long c, long m) {
        if (m <= 0) {
            throw new IllegalArgumentException("El módulo m debe ser mayor que cero.");
        }
        if (semilla < 0 || semilla >= m) {
            throw new IllegalArgumentException("La semilla debe cumplir 0 <= X(0) < m.");
        }
        if (a < 0 || a >= m) {
            throw new IllegalArgumentException("El multiplicador a debe cumplir 0 <= a < m.");
        }
        if (c < 0 || c >= m) {
            throw new IllegalArgumentException("El incremento c debe cumplir 0 <= c < m.");
        }

        this.semilla = semilla;
        this.a = a;
        this.c = c;
        this.m = m;
        this.estado = semilla;
    }

    public void reiniciar() {
        estado = semilla;
    }

    /**
     * Calcula X(n+1). El producto a * estado es seguro en long para estos
     * parámetros (aprox. 7.1e15, muy por debajo de Long.MAX_VALUE).
     */
    public long siguienteX() {
        estado = (a * estado + c) % m;
        return estado;
    }

    public double normalizar(long x) {
        return (double) x / (double) m;
    }

    public List<RegistroLCG> generar(int cantidad) {
        if (cantidad < 0) {
            throw new IllegalArgumentException("La cantidad a generar no puede ser negativa.");
        }

        List<RegistroLCG> registros = new ArrayList<>(Math.max(cantidad, 0));
        if (cantidad == 0) {
            return registros;
        }

        reiniciar();

        long x = estado;
        registros.add(new RegistroLCG(0, x, normalizar(x)));

        for (int n = 1; n < cantidad; n++) {
            x = siguienteX();
            registros.add(new RegistroLCG(n, x, normalizar(x)));
        }
        return registros;
    }

    public long getA() {
        return a;
    }

    public long getC() {
        return c;
    }

    public long getM() {
        return m;
    }

    public long getSemilla() {
        return semilla;
    }
}
