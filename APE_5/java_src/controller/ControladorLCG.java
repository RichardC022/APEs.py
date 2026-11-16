package controller;

import model.AnalizadorLCG;
import model.GeneradorLCG;
import model.RegistroLCG;
import model.ResultadoHullDobell;
import model.ResumenEstadistico;
import view.VistaLCG;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

/** Coordina generación, análisis y exportación CSV. */
public class ControladorLCG {
    private final GeneradorLCG generador;
    private final VistaLCG vista;
    private final int cantidad;
    private final Path rutaSalida;

    public ControladorLCG(long semilla, int cantidad, Path rutaSalida) {
        if (cantidad < 0) {
            throw new IllegalArgumentException(
                    "La cantidad a generar no puede ser negativa.");
        }
        this.generador = new GeneradorLCG(semilla);
        this.vista = new VistaLCG();
        this.cantidad = cantidad;
        this.rutaSalida = rutaSalida.toAbsolutePath();
    }

    public boolean ejecutar() {
        try {
            vista.mostrarInicio(generador.getSemilla(), cantidad);

            List<RegistroLCG> registros = generador.generar(cantidad);
            ResultadoHullDobell hull = AnalizadorLCG.verificarHullDobell(generador);
            int[] repeticion = AnalizadorLCG.detectarRepeticion(registros);
            ResumenEstadistico resumen = AnalizadorLCG.resumen(registros, 10);

            vista.mostrarResumen(generador, registros, hull, repeticion,
                    resumen, rutaSalida);

            if (!guardarCSV(registros)) {
                return false;
            }

            vista.mostrarFin(rutaSalida.toString());
            return true;
        } catch (IllegalArgumentException error) {
            vista.mostrarError(error.getMessage());
            return false;
        }
    }

    private boolean guardarCSV(List<RegistroLCG> registros) {
        try {
            Path directorio = rutaSalida.getParent();
            if (directorio != null) {
                Files.createDirectories(directorio);
            }

            try (BufferedWriter writer = Files.newBufferedWriter(
                    rutaSalida, StandardCharsets.UTF_8)) {
                writer.write("n,X,U");
                writer.newLine();
                for (RegistroLCG registro : registros) {
                    writer.write(registro.toCSV());
                    writer.newLine();
                }
            }
            return true;
        } catch (IOException error) {
            vista.mostrarError("No se pudo escribir " + rutaSalida
                    + ": " + error.getMessage());
            return false;
        }
    }
}
