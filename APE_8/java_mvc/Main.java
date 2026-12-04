import java.util.Locale;

import controller.SimulacionController;
import model.TransformadaModel;
import view.ConsolaView;

/**
 * Punto de entrada de la práctica de transformada inversa en Java.
 */
public class Main {

    /** Crea el MVC y ejecuta la simulación con N = 10 000 y semilla 42. */
    public static void main(String[] args) {
        try {
            System.out.println("Generación de variables aleatorias "
                    + "mediante transformada inversa");
            System.out.printf(Locale.US, "N = %,d | semilla = %d%n",
                    TransformadaModel.N, TransformadaModel.SEMILLA);

            TransformadaModel modelo = new TransformadaModel();
            ConsolaView vista = new ConsolaView();
            new SimulacionController(modelo, vista).ejecutar();
        } catch (IllegalArgumentException e) {
            System.err.println("Error de configuración: " + e.getMessage());
            System.exit(1);
        }
    }
}
