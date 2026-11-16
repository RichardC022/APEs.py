package view;

import model.GeneradorLCG;
import model.RegistroLCG;
import model.ResultadoHullDobell;
import model.ResumenEstadistico;

import java.nio.file.Path;
import java.util.List;

/** Salida de consola para la implementación Java del LCG. */
public class VistaLCG {

    public void mostrarInicio(long semilla, int cantidad) {
        System.out.println("=".repeat(78));
        System.out.println("   GENERADOR CONGRUENCIAL LINEAL (LCG) - JAVA");
        System.out.println("=".repeat(78));
        System.out.println("   X(n+1) = (a * X(n) + c) mod m");
        System.out.println("   U(n)   = X(n) / m");
        System.out.println("   a = 1664525, c = 1013904223, m = 2^32");
        System.out.println("   Semilla X(0) = " + semilla + " | valores = " + cantidad);
        System.out.println("=".repeat(78));
    }

    public void mostrarResumen(GeneradorLCG generador, List<RegistroLCG> registros,
            ResultadoHullDobell hull, int[] repeticion,
            ResumenEstadistico resumen, Path rutaCSV) {

        System.out.println("\nPrimeras 10 observaciones:");
        System.out.printf("%4s %12s %16s%n", "n", "X(n)", "U(n)");
        System.out.println("-".repeat(36));
        int limite = Math.min(10, registros.size());
        for (int i = 0; i < limite; i++) {
            RegistroLCG registro = registros.get(i);
            System.out.printf("%4d %12d %16.10f%n",
                    registro.getN(), registro.getX(), registro.getU());
        }

        System.out.println("\nEstadísticas de U(n):");
        System.out.printf("  media      = %.10f  (teórica 0.5)%n", resumen.getMedia());
        System.out.printf("  varianza   = %.10f  (teórica 0.0833333333)%n",
                resumen.getVarianza());
        System.out.printf("  desviación = %.10f%n", resumen.getDesviacion());
        System.out.printf("  mínimo     = %.10f%n", resumen.getMinimo());
        System.out.printf("  máximo     = %.10f%n", resumen.getMaximo());

        System.out.println("\nPrueba chi-cuadrado de uniformidad:");
        System.out.println("  bins       = " + resumen.getConteos().length);
        System.out.printf("  chi²       = %.6f%n", resumen.getChi2());
        System.out.println("  gl         = " + resumen.getGl());
        System.out.printf("  crítico    = %.6f (α = 0.05)%n",
                resumen.getValorCritico());
        System.out.println("  resultado  = " + (resumen.isPasaUniformidad()
                ? "NO se rechaza H0 (uniforme)" : "se rechaza H0"));

        System.out.println("\nCondiciones de Hull-Dobell:");
        System.out.println("  mcd(c, m) = " + hull.getMcdCM()
                + " -> coprimos: " + hull.isCoprimosCM());
        System.out.println("  (a-1) divisible por factores primos de m: "
                + hull.isDivisibleFactores());
        System.out.println("  condición de múltiplo de 4: "
                + hull.isCondicionMultiplo4());
        System.out.println("  período completo teórico: " + hull.isPeriodoCompleto());

        if (repeticion == null) {
            System.out.println("\nPeríodo observado: no se repitió ningún X(n) dentro de los "
                    + resumen.getN() + " valores generados.");
        } else {
            System.out.println("\nPeríodo observado: X = " + registros.get(repeticion[0]).getX()
                    + " se repitió en n = " + repeticion[0]
                    + " y n = " + repeticion[1] + ".");
        }

        System.out.println("\nCSV generado: " + rutaCSV);
    }

    public void mostrarFin(String rutaArchivo) {
        System.out.println("=".repeat(78));
        System.out.println("Generación finalizada.");
        System.out.println("Archivo CSV: " + rutaArchivo);
        System.out.println("=".repeat(78));
    }

    public void mostrarError(String mensaje) {
        System.err.println("ERROR: " + mensaje);
    }
}
