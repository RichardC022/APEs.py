package model;

import java.util.List;

/** Resultado de verificar las condiciones de Hull-Dobell. */
public class ResultadoHullDobell {
    private final long mcdCM;
    private final List<Long> factoresPrimosM;
    private final boolean coprimosCM;
    private final boolean divisibleFactores;
    private final boolean condicionMultiplo4;
    private final boolean periodoCompleto;

    public ResultadoHullDobell(long mcdCM, List<Long> factoresPrimosM,
            boolean coprimosCM, boolean divisibleFactores,
            boolean condicionMultiplo4, boolean periodoCompleto) {
        this.mcdCM = mcdCM;
        this.factoresPrimosM = factoresPrimosM;
        this.coprimosCM = coprimosCM;
        this.divisibleFactores = divisibleFactores;
        this.condicionMultiplo4 = condicionMultiplo4;
        this.periodoCompleto = periodoCompleto;
    }

    public long getMcdCM() {
        return mcdCM;
    }

    public List<Long> getFactoresPrimosM() {
        return factoresPrimosM;
    }

    public boolean isCoprimosCM() {
        return coprimosCM;
    }

    public boolean isDivisibleFactores() {
        return divisibleFactores;
    }

    public boolean isCondicionMultiplo4() {
        return condicionMultiplo4;
    }

    public boolean isPeriodoCompleto() {
        return periodoCompleto;
    }
}
