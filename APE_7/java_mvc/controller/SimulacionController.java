package controller;

import java.io.IOException;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;

import model.MonteCarloModel;
import view.ConsolaVista;

/**
 * Controlador que ejecuta las pruebas y coordina modelo y vista.
 */
public class SimulacionController {

    public static final int[] TAMANOS = {1000, 10000, 100000, 1000000};

    private final MonteCarloModel modelo;
    private final ConsolaVista vista;
    private final Path rutaCsv;

    public SimulacionController(MonteCarloModel modelo, ConsolaVista vista) {
        this(modelo, vista, Paths.get("java_mvc", "resultados_java.csv"));
    }

    public SimulacionController(MonteCarloModel modelo, ConsolaVista vista, Path rutaCsv) {
        this.modelo = modelo;
        this.vista = vista;
        this.rutaCsv = rutaCsv;
    }

    public List<MonteCarloModel.Resultado> ejecutar() throws IOException {
        return ejecutar(TAMANOS);
    }

    public List<MonteCarloModel.Resultado> ejecutar(int[] tamanos) throws IOException {
        List<MonteCarloModel.Resultado> resultados = new ArrayList<>();
        for (int n : tamanos) {
            resultados.add(modelo.simular(n));
        }

        vista.mostrarTabla(resultados);
        vista.guardarCSV(resultados, rutaCsv);
        return resultados;
    }
}
