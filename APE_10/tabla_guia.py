"""Tabla comparativa para la guía, extraída directamente del modelo simulado.

Ejecutar desde APE_10 con:  python tabla_guia.py
Usa exactamente la misma configuración que main.py: N = 10 000 y semilla = 42.
"""

from __future__ import annotations

import pandas as pd

from model.modelo import SEMILLA, ModeloDistribuciones

COLUMNAS = [
    "Distribución",
    "Media teórica",
    "Media experimental",
    "Varianza teórica",
    "Varianza experimental",
    "Tasa de aceptación (%)",
    "Diferencia vs 50%",
]


def construir_tabla(n: int = 10_000, semilla: int = SEMILLA) -> pd.DataFrame:
    """Simula las 9 distribuciones con el modelo y devuelve la tabla de la guía."""
    modelo = ModeloDistribuciones(n=n, semilla=semilla)
    filas = []
    for indice, especificacion in enumerate(modelo.distribuciones):
        r = modelo.simular(especificacion, indice)
        filas.append({
            "Distribución": r.nombre,
            "Media teórica": r.media_teorica,
            "Media experimental": r.media_experimental,
            "Varianza teórica": r.varianza_teorica,
            "Varianza experimental": r.varianza_experimental,
            "Tasa de aceptación (%)": r.tasa_aceptacion_pct,
            "Diferencia vs 50%": r.diferencia_referencia_pp,
        })
    return pd.DataFrame(filas, columns=COLUMNAS)


def _a_markdown(tabla: pd.DataFrame, decimales: int = 4) -> str:
    """Genera una tabla Markdown sin depender del paquete tabulate."""
    def fmt(valor: object) -> str:
        if isinstance(valor, str):
            return valor
        return f"{float(valor):.{decimales}f}"
    cabecera = "| " + " | ".join(tabla.columns) + " |"
    separador = "| " + " | ".join("---" for _ in tabla.columns) + " |"
    cuerpo = [
        "| " + " | ".join(fmt(v) for v in fila) + " |"
        for fila in tabla.itertuples(index=False, name=None)
    ]
    return "\n".join([cabecera, separador, *cuerpo])


def main() -> None:
    """Imprime la tabla formateada con pandas y en formato Markdown."""
    tabla = construir_tabla()
    tabla_redondeada = tabla.round(4)

    print("=" * 100)
    print("TABLA PARA LA GUÍA | N = 10 000 | semilla = 42")
    print("=" * 100)
    print(tabla_redondeada.to_string(index=False, justify="center"))
    print("\n--- Markdown (copiar y pegar en Word) ---\n")
    print(_a_markdown(tabla, decimales=4))


if __name__ == "__main__":
    main()
