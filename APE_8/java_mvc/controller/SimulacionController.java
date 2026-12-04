package controller;

import java.util.ArrayList;
import java.util.List;

import model.ResumenUniforme;
import model.ResultadoEstadistico;
import model.TransformadaModel;
import view.ConsolaView;

/**
 * Controlador que coordina los cinco experimentos entre modelo y vista.
 */
public class SimulacionController {

    private static final int CLASES_HISTOGRAMA = 20;

    private final TransformadaModel modelo;
    private final ConsolaView vista;

    /**
     * Construye el controlador con el modelo y la vista que va a coordinar.
     *
     * @param modelo modelo puro de la simulación
     * @param vista vista de consola
     */
    public SimulacionController(TransformadaModel modelo, ConsolaView vista) {
        this.modelo = modelo;
        this.vista = vista;
    }

    /**
     * Ejecuta en orden los cinco experimentos de la práctica.
     *
     * @return lista de resultados, uno por cada tasa λ evaluada
     */
    public List<ResultadoEstadistico> ejecutar() {
        // Experimento 1: uniformes con semilla fija.
        vista.mostrarEncabezado(1, "generación de uniformes U(0, 1)");
        double[] uniformes = modelo.generarUniformes();
        ResumenUniforme resumen = modelo.resumenUniforme(uniformes);
        vista.mostrarUniformes(uniformes, resumen, modelo.getSemilla());

        // Experimentos 2 a 4: una tasa λ por experimento.
        List<ResultadoEstadistico> resultados = new ArrayList<>();
        for (int i = 0; i < TransformadaModel.TASAS.length; i++) {
            double lambda = TransformadaModel.TASAS[i];
            vista.mostrarEncabezado(2 + i,
                    String.format(java.util.Locale.US,
                            "transformada inversa con λ = %.1f", lambda));
            double[] exponenciales = modelo.transformarInversa(uniformes, lambda);
            ResultadoEstadistico resultado = modelo.comparar(exponenciales, lambda);
            resultados.add(resultado);
            vista.mostrarResultadoTasa(resultado);
        }

        // Experimento 5: comparación entre tasas e histograma ASCII.
        vista.mostrarEncabezado(5, "comparación entre tasas e histograma ASCII");
        vista.mostrarTablaComparativa(resultados);
        double lambda = TransformadaModel.TASAS[0];
        double maximo = TransformadaModel.limiteGrafico(lambda);
        vista.mostrarHistogramaAscii(
                modelo.contarPorClases(resultados.get(0).valores(),
                        CLASES_HISTOGRAMA, maximo),
                CLASES_HISTOGRAMA, maximo, lambda);
        return resultados;
    }
}
