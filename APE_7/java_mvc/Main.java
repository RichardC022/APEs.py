import controller.SimulacionController;
import model.MonteCarloModel;
import view.ConsolaVista;

/**
 * Punto de entrada de la aplicación Java.
 */
public class Main {

    public static void main(String[] args) {
        try {
            MonteCarloModel modelo;
            if (args.length > 0 && args[0].equalsIgnoreCase("aleatoria")) {
                modelo = new MonteCarloModel();
            } else {
                long semilla = args.length > 0 ? Long.parseLong(args[0]) : 12345L;
                modelo = new MonteCarloModel(semilla);
            }

            System.out.printf("Semilla: %s%n",
                    modelo.isUsarSemilla() ? modelo.getSemilla() : "aleatoria");

            ConsolaVista vista = new ConsolaVista();
            new SimulacionController(modelo, vista).ejecutar();
        } catch (NumberFormatException e) {
            System.err.println("Semilla inválida. Usa un número entero o 'aleatoria'.");
            System.exit(1);
        } catch (java.io.IOException e) {
            System.err.println("Error al guardar el CSV: " + e.getMessage());
            System.exit(1);
        }
    }
}
