"""Controlador: benchmark Python vs Java para el LCG y las pruebas."""

import statistics
import subprocess
import time
from pathlib import Path

import pandas as pd

from modelo.generador_lcg import BUENA, GeneradorLCG
from modelo.pruebas_estadisticas import prueba_chi_cuadrado, prueba_ks

RAIZ = Path(__file__).resolve().parent.parent
DIR_JAVA = RAIZ / "java"
DIR_RESULTADOS = RAIZ / "resultados"
TAMANOS = [1_000, 10_000, 100_000, 1_000_000]


def medir_python(n: int, repeticiones: int = 3) -> tuple:
    """Mide generacion + Chi-cuadrado + KS en Python (mediana de repeticiones)."""
    tiempos = []
    chi = None
    ks = None

    for _ in range(repeticiones):
        inicio = time.perf_counter()
        datos = GeneradorLCG(BUENA).generar(n)
        chi = prueba_chi_cuadrado(datos, k=10)
        ks = prueba_ks(datos, detallado=False)
        tiempos.append((time.perf_counter() - inicio) * 1000.0)

    return statistics.median(tiempos), chi, ks


def compilar_java() -> Path:
    fuente = DIR_JAVA / "ValidacionLCG.java"
    clase = DIR_JAVA / "ValidacionLCG.class"

    if not fuente.exists():
        raise FileNotFoundError(f"No se encontro {fuente}")

    if not clase.exists() or fuente.stat().st_mtime > clase.stat().st_mtime:
        print("Compilando ValidacionLCG.java ...")
        subprocess.run(["javac", str(fuente)], check=True)

    return clase


def ejecutar_java() -> dict:
    """Ejecuta el benchmark Java y parsea su salida CSV."""
    compilar_java()
    proceso = subprocess.run(
        ["java", "-cp", str(DIR_JAVA), "ValidacionLCG"],
        capture_output=True,
        text=True,
        check=True,
    )

    resultados = {}
    for linea in proceso.stdout.strip().splitlines():
        partes = linea.strip().split(";")
        if len(partes) != 5 or not partes[0].isdigit():
            continue
        resultados[int(partes[0])] = {
            "tiempo_java": float(partes[1]),
            "chi2_java": float(partes[2]),
            "ks_java": float(partes[3]),
            "decision_java": partes[4],
        }

    if not resultados:
        raise RuntimeError(
            "No se pudo interpretar la salida de Java:\n" + proceso.stdout
        )
    return resultados


def ejecutar_benchmark(
    tamanos: list | None = None, repeticiones: int = 3
) -> tuple:
    """Consolida tiempos y estadisticos de Python y Java."""
    tamanos = tamanos or TAMANOS
    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)

    print("Ejecutando benchmark en Java ...")
    java = ejecutar_java()

    filas = []
    diferencias_chi = []
    diferencias_ks = []

    for n in tamanos:
        print(f"Midiendo N = {n:,} ...")
        tiempo_python, chi, ks = medir_python(n, repeticiones=repeticiones)

        datos_java = java.get(n)
        if datos_java is None:
            raise RuntimeError(f"Java no reporto resultados para N = {n}")

        diferencias_chi.append(abs(chi["chi2"] - datos_java["chi2_java"]))
        diferencias_ks.append(abs(ks["D"] - datos_java["ks_java"]))

        decision = (
            "No se rechaza H0"
            if chi["p_valor"] >= 0.05 and ks["p_valor"] >= 0.05
            else "Se rechaza H0"
        )

        filas.append(
            {
                "N": n,
                "Tiempo Python (ms)": round(tiempo_python, 3),
                "Tiempo Java (ms)": round(datos_java["tiempo_java"], 3),
                "Estadístico Chi2": round(chi["chi2"], 4),
                "Estadístico KS": round(ks["D"], 6),
                "Decisión H0": decision,
            }
        )

    tabla = pd.DataFrame(filas)
    tabla.to_csv(DIR_RESULTADOS / "benchmark_comparativo.csv", index=False)

    print(
        "\nDiferencia maxima Python-Java: "
        f"Chi2 = {max(diferencias_chi):.3e}, "
        f"KS = {max(diferencias_ks):.3e}"
    )
    return tabla, java
