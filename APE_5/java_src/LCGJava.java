import controller.ControladorLCG;

import java.nio.file.Path;

/**
 * Punto de entrada Java del LCG.
 *
 * Uso: java -cp build LCGJava [semilla] [cantidad]
 */
public class LCGJava {
    public static void main(String[] args) {
        if (args.length > 2) {
            System.err.println("Uso: java -cp build LCGJava [semilla] [cantidad]");
            System.exit(2);
        }

        long semilla = 12345L;
        int cantidad = 10000;

        try {
            if (args.length >= 1) {
                semilla = Long.parseLong(args[0]);
            }
            if (args.length == 2) {
                cantidad = Integer.parseInt(args[1]);
            }
        } catch (NumberFormatException error) {
            System.err.println("La semilla y la cantidad deben ser números enteros.");
            System.exit(2);
        }

        if (cantidad < 0) {
            System.err.println("La cantidad no puede ser negativa.");
            System.exit(2);
        }

        // La corrida oficial conserva el nombre resultados_java.csv; las demás
        // semillas usan un nombre propio para no sobrescribir la comparación.
        Path salida = (semilla == 12345L)
                ? Path.of("resultados_java.csv")
                : Path.of("resultados_java_semilla_" + semilla + ".csv");

        ControladorLCG controlador = new ControladorLCG(semilla, cantidad, salida);
        if (!controlador.ejecutar()) {
            System.exit(1);
        }
    }
}
