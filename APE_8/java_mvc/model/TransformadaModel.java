package model;

import java.util.Random;

/**
 * Modelo puro de la práctica de transformada inversa.
 *
 * <p>Genera {@code N = 10 000} uniformes continuos en (0, 1) con la semilla
 * fija 42 y aplica {@code X = -ln(1 - U) / λ}. Calcula medias, varianzas
 * muestrales, valores teóricos y errores porcentuales sin imprimir ni
 * dibujar nada.</p>
 */
public class TransformadaModel {

    public static final int N = 10_000;
    public static final long SEMILLA = 42L;
    public static final double[] TASAS = {0.5, 1.0, 2.0};

    private final int n;
    private final long semilla;

    /** Crea el modelo con los valores por defecto: N = 10 000 y semilla 42. */
    public TransformadaModel() {
        this(N, SEMILLA);
    }

    /**
     * Crea el modelo con un tamaño de muestra y una semilla dados.
     *
     * @param n número de observaciones (debe ser positivo)
     * @param semilla semilla del generador {@link Random}
     */
    public TransformadaModel(int n, long semilla) {
        if (n <= 0) {
            throw new IllegalArgumentException(
                    "El tamaño de muestra N debe ser positivo.");
        }
        this.n = n;
        this.semilla = semilla;
    }

    /** Devuelve el tamaño de muestra configurado. */
    public int getN() {
        return n;
    }

    /** Devuelve la semilla configurada. */
    public long getSemilla() {
        return semilla;
    }

    /**
     * Genera N números uniformes en el intervalo abierto (0, 1).
     *
     * <p>{@link Random#nextDouble()} pertenece a [0, 1); se sustituye el cero
     * por el menor double positivo para evitar {@code ln(1 - 0)} sin efectos,
     * aunque el resultado sea equivalente.</p>
     *
     * @return arreglo con la muestra uniforme
     */
    public double[] generarUniformes() {
        Random aleatorio = new Random(semilla);
        double[] uniformes = new double[n];
        for (int i = 0; i < n; i++) {
            double valor = aleatorio.nextDouble();
            uniformes[i] = (valor == 0.0) ? Double.MIN_VALUE : valor;
        }
        return uniformes;
    }

    /**
     * Valida que la tasa λ sea un número finito mayor que cero.
     *
     * @param lambda tasa a validar
     * @throws IllegalArgumentException si λ no cumple la condición
     */
    public static void validarLambda(double lambda) {
        if (!Double.isFinite(lambda) || lambda <= 0.0) {
            throw new IllegalArgumentException(
                    "La tasa λ debe ser un número finito mayor que cero.");
        }
    }

    /**
     * Aplica la transformada inversa X = -ln(1 - U) / λ a cada uniforme.
     *
     * @param uniformes muestra en (0, 1)
     * @param lambda tasa positiva de la exponencial
     * @return arreglo con la muestra exponencial resultante
     */
    public double[] transformarInversa(double[] uniformes, double lambda) {
        validarLambda(lambda);
        validarMuestra(uniformes);
        double[] exponenciales = new double[uniformes.length];
        for (int i = 0; i < uniformes.length; i++) {
            if (uniformes[i] <= 0.0 || uniformes[i] >= 1.0) {
                throw new IllegalArgumentException(
                        "Los uniformes deben estar en el intervalo abierto (0, 1).");
            }
            exponenciales[i] = -Math.log(1.0 - uniformes[i]) / lambda;
        }
        return exponenciales;
    }

    /**
     * Calcula la media aritmética de una muestra.
     *
     * @param datos muestra no vacía
     * @return media experimental
     */
    public double calcularMedia(double[] datos) {
        validarMuestra(datos);
        double suma = 0.0;
        for (double dato : datos) {
            suma += dato;
        }
        return suma / datos.length;
    }

    /**
     * Calcula la varianza muestral con corrección de Bessel (ddof = 1).
     *
     * @param datos muestra con al menos dos valores
     * @return varianza experimental
     */
    public double calcularVarianzaMuestral(double[] datos) {
        validarMuestra(datos);
        if (datos.length < 2) {
            throw new IllegalArgumentException(
                    "Se necesitan al menos dos datos para la varianza muestral.");
        }
        double media = calcularMedia(datos);
        double sumaCuadrados = 0.0;
        for (double dato : datos) {
            double diferencia = dato - media;
            sumaCuadrados += diferencia * diferencia;
        }
        return sumaCuadrados / (datos.length - 1);
    }

    /**
     * Calcula el error porcentual absoluto entre un valor experimental y uno teórico.
     *
     * @param experimental valor obtenido de la simulación
     * @param teorico valor de referencia (debe ser finito y no nulo)
     * @return error porcentual absoluto
     */
    public static double calcularErrorPorcentual(
            double experimental, double teorico) {
        if (teorico == 0.0 || !Double.isFinite(teorico)) {
            throw new IllegalArgumentException(
                    "El valor teórico debe ser finito y distinto de cero.");
        }
        return Math.abs((experimental - teorico) / teorico) * 100.0;
    }

    /**
     * Resume la muestra uniforme frente a su distribución teórica.
     *
     * @param uniformes muestra generada en (0, 1)
     * @return DTO con media 1/2, varianza 1/12 y sus errores
     */
    public ResumenUniforme resumenUniforme(double[] uniformes) {
        double media = calcularMedia(uniformes);
        double varianza = calcularVarianzaMuestral(uniformes);
        double mediaTeorica = 0.5;
        double varianzaTeorica = 1.0 / 12.0;
        return new ResumenUniforme(
                uniformes.length,
                media,
                varianza,
                mediaTeorica,
                varianzaTeorica,
                calcularErrorPorcentual(media, mediaTeorica),
                calcularErrorPorcentual(varianza, varianzaTeorica));
    }

    /**
     * Compara una muestra exponencial con su media 1/λ y su varianza 1/λ².
     *
     * @param valores muestra exponencial generada
     * @param lambda tasa positiva
     * @return DTO con métricas experimentales, teóricas y errores
     */
    public ResultadoEstadistico comparar(double[] valores, double lambda) {
        validarLambda(lambda);
        double media = calcularMedia(valores);
        double varianza = calcularVarianzaMuestral(valores);
        double mediaTeorica = 1.0 / lambda;
        double varianzaTeorica = 1.0 / (lambda * lambda);
        return new ResultadoEstadistico(
                lambda,
                valores,
                media,
                varianza,
                mediaTeorica,
                varianzaTeorica,
                calcularErrorPorcentual(media, mediaTeorica),
                calcularErrorPorcentual(varianza, varianzaTeorica));
    }

    /**
     * Devuelve el extremo superior usado para visualizar la exponencial.
     *
     * @param lambda tasa positiva
     * @return 8 / λ, punto donde la densidad ya es prácticamente nula
     */
    public static double limiteGrafico(double lambda) {
        validarLambda(lambda);
        return 8.0 / lambda;
    }

    /**
     * Cuenta cuántas observaciones caen en cada clase del histograma ASCII.
     *
     * @param datos muestra a discretizar
     * @param clases número de intervalos
     * @param maximo extremo superior del rango [0, maximo)
     * @return arreglo con el conteo de cada clase
     */
    public int[] contarPorClases(double[] datos, int clases, double maximo) {
        validarMuestra(datos);
        if (clases <= 0 || !Double.isFinite(maximo) || maximo <= 0.0) {
            throw new IllegalArgumentException(
                    "El número de clases y el máximo deben ser positivos.");
        }
        int[] conteos = new int[clases];
        for (double dato : datos) {
            if (dato < 0.0 || dato >= maximo) {
                continue;
            }
            int indice = (int) (dato / maximo * clases);
            conteos[Math.min(indice, clases - 1)]++;
        }
        return conteos;
    }

    /** Verifica que la muestra no sea nula ni esté vacía. */
    private static void validarMuestra(double[] datos) {
        if (datos == null || datos.length == 0) {
            throw new IllegalArgumentException("La muestra de datos no puede estar vacía.");
        }
    }
}
