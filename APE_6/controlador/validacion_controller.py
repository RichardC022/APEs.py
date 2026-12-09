"""Controlador: orquesta generacion, pruebas, tablas y graficas."""

from pathlib import Path

import pandas as pd

from modelo.generador_lcg import BUENA, MALA, GeneradorLCG
from modelo.pruebas_estadisticas import prueba_chi_cuadrado, prueba_ks
from vista.consola import (
    mostrar_resumen_comparativo,
    mostrar_resultado_ks,
    mostrar_tabla_chi,
    titulo,
)
from vista.graficas import graficar_chi, graficar_comparativa, graficar_ks

RAIZ = Path(__file__).resolve().parent.parent
DIR_RESULTADOS = RAIZ / "resultados"


def _slug(nombre: str) -> str:
    return nombre.lower().replace(" ", "_")


def _guardar_csv(datos, ruta: Path) -> None:
    tabla = pd.DataFrame(
        {"indice": range(1, len(datos) + 1), "u": datos}
    )
    tabla.to_csv(ruta, index=False)


def validar_configuracion(
    configuracion,
    n: int = 10_000,
    k: int = 10,
    alfa: float = 0.05,
) -> tuple:
    """Genera la muestra, ejecuta ambas pruebas y guarda resultados."""
    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)
    slug = _slug(configuracion.nombre)

    generador = GeneradorLCG(configuracion)
    datos = generador.generar(n)

    ruta_csv = DIR_RESULTADOS / f"{slug}.csv"
    _guardar_csv(datos, ruta_csv)
    print(f"CSV guardado: {ruta_csv}")

    chi = prueba_chi_cuadrado(datos, k=k, alfa=alfa)
    ks = prueba_ks(datos, alfa=alfa, detallado=True)

    mostrar_tabla_chi(chi, configuracion.nombre)
    mostrar_resultado_ks(ks, configuracion.nombre)

    graficar_chi(chi, DIR_RESULTADOS / f"chi_{slug}.png", configuracion.nombre)
    graficar_ks(ks, DIR_RESULTADOS / f"ks_{slug}.png", configuracion.nombre)

    return datos, chi, ks


def _guardar_resumen(resultados: dict) -> None:
    filas = []
    for nombre, datos in resultados.items():
        chi = datos["chi"]
        ks = datos["ks"]
        filas.append(
            {
                "configuracion": nombre,
                "n": chi["n"],
                "chi2": chi["chi2"],
                "gl": chi["gl"],
                "p_chi2": chi["p_valor"],
                "decision_chi2": chi["decision"],
                "D_ks": ks["D"],
                "p_ks": ks["p_valor"],
                "decision_ks": ks["decision"],
            }
        )
    pd.DataFrame(filas).to_csv(
        DIR_RESULTADOS / "resumen_validacion.csv", index=False
    )


def ejecutar_validacion(
    n: int = 10_000, k: int = 10, alfa: float = 0.05, mostrar: bool = True
) -> dict:
    """Ejecuta la practica completa para LCG bueno y LCG malo."""
    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)

    titulo("VALIDACION ESTADISTICA DE NUMEROS PSEUDOALEATORIOS")
    print(f"N = {n} | k = {k} | alfa = {alfa}")

    resultados = {}
    for configuracion in (BUENA, MALA):
        print(f"\n>>> Generando {n} valores con {configuracion.nombre} ...")
        _, chi, ks = validar_configuracion(configuracion, n=n, k=k, alfa=alfa)
        resultados[configuracion.nombre] = {"chi": chi, "ks": ks}

    mostrar_resumen_comparativo(resultados)
    graficar_comparativa(resultados, DIR_RESULTADOS / "comparativa.png", mostrar=mostrar)
    _guardar_resumen(resultados)

    print(f"\nResultados guardados en: {DIR_RESULTADOS}")
    return resultados
