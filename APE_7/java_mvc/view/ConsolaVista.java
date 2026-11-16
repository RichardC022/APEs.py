package view;

import java.io.IOException;
import java.io.Writer;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Locale;

import model.MonteCarloModel;

/**
 * Vista de consola y exportación de resultados a CSV.
 */
public class ConsolaVista {

    public void mostrarTabla(List<MonteCarloModel.Resultado> resultados) {
        System.out.println();
        System.out.println("Resultados Java - Estimación de π con Monte Carlo");
        System.out.println("-".repeat(78));
        System.out.printf(Locale.US, "%12s | %12s | %12s | %15s | %12s%n",
                "N", "π estimado", "Valor real", "Error absoluto", "Tiempo (ms)");
        System.out.println("-".repeat(78));

        for (MonteCarloModel.Resultado r : resultados) {
            System.out.printf(Locale.US, "%12d | %12.6f | %12.6f | %15.8f | %12.3f%n",
                    r.getN(), r.getPiEstimado(), r.getValorReal(),
                    r.getErrorAbsoluto(), r.getTiempoMs());
        }

        System.out.println("-".repeat(78));
        System.out.printf(Locale.US, "Valor real de π: %.10f%n", MonteCarloModel.PI_REAL);
    }

    public void guardarCSV(List<MonteCarloModel.Resultado> resultados, Path ruta)
            throws IOException {
        try (Writer writer = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
            writer.write("n,pi_estimado,valor_real,error_absoluto,tiempo_ms,dentro\n");
            for (MonteCarloModel.Resultado r : resultados) {
                writer.write(String.format(Locale.US, "%d,%.10f,%.10f,%.10f,%.3f,%d%n",
                        r.getN(), r.getPiEstimado(), r.getValorReal(),
                        r.getErrorAbsoluto(), r.getTiempoMs(), r.getDentro()));
            }
        }
        System.out.println("\nResultados exportados a: " + ruta.toAbsolutePath());
    }
}
