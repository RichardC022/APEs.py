package model;

/**
 * Generador congruencial lineal (LCG) de 64 bits.
 *
 * <p>Idéntico al de Python para que ambos lenguajes produzcan la misma
 * secuencia pseudoaleatoria:
 * {@code estado = (A * estado + C) mod 2^64}. En Java el desbordamiento de
 * {@code long} implementa de forma natural la aritmética módulo 2^64.</p>
 */
public class LCG {

    public static final long A = 6364136223846793005L;
    public static final long C = 1442695040888963407L;
    private static final double DOS_ELEVADO_53 = 1.0 / 9007199254740992.0; // 2^-53

    private long estado;

    public LCG(long semilla) {
        this.estado = semilla;
    }

    /** Avanza el estado y devuelve el valor de 64 bits sin signo. */
    public long siguienteU64() {
        estado = A * estado + C; // desbordamiento long = mod 2^64
        return estado;
    }

    /** Número en [0, 1) usando los 53 bits altos (misma precisión que Python). */
    public double siguienteDouble() {
        return (siguienteU64() >>> 11) * DOS_ELEVADO_53;
    }
}
