"""Benchmark Monte Carlo para estimar pi usando el LCG del proyecto.

Mide unicamente el ciclo de generacion y calculo (excluye arranque/IO/compilacion).
Compara Python vs Java para N = 10^3, 10^4, 10^5, 10^6.
"""

from __future__ import annotations

import math
import statistics
import subprocess
import time
from pathlib import Path

# Parametros del LCG (mismos que modelo/generador_lcg.py - BUENA)
A = 1664525
C = 1013904223
M = 2**32
SEMILLA = 12345

RAIZ = Path(__file__).resolve().parent
DIR_JAVA = RAIZ / "java"
TAMANOS = [1_000, 10_000, 100_000, 1_000_000]


def estimar_pi_python(n: int) -> tuple[float, float]:
    """Devuelve (pi_estimado, tiempo_ms) midiendo solo el ciclo."""
    x = SEMILLA % M
    dentro = 0
    a, c, m = A, C, M

    inicio = time.perf_counter()
    for _ in range(n):
        x = (a * x + c) % m
        u = x / m
        x = (a * x + c) % m
        v = x / m
        if u * u + v * v <= 1.0:
            dentro += 1
    fin = time.perf_counter()

    return 4.0 * dentro / n, (fin - inicio) * 1000.0


def medir_python(n: int, repeticiones: int = 3) -> tuple[float, float]:
    """Mediana de repeticiones; pi es determinista (misma semilla)."""
    tiempos = []
    pi = 0.0
    for _ in range(repeticiones):
        pi, t = estimar_pi_python(n)
        tiempos.append(t)
    return pi, statistics.median(tiempos)


def compilar_java() -> None:
    fuente = DIR_JAVA / "MonteCarloPi.java"
    clase = DIR_JAVA / "MonteCarloPi.class"
    if not fuente.exists():
        raise FileNotFoundError(f"No se encontro {fuente}")
    if not clase.exists() or fuente.stat().st_mtime > clase.stat().st_mtime:
        subprocess.run(["javac", str(fuente)], check=True, capture_output=True, text=True)


def ejecutar_java() -> dict[int, tuple[float, float]]:
    compilar_java()
    proc = subprocess.run(
        ["java", "-cp", str(DIR_JAVA), "MonteCarloPi"],
        capture_output=True,
        text=True,
        check=True,
    )
    resultados: dict[int, tuple[float, float]] = {}
    for linea in proc.stdout.strip().splitlines():
        partes = linea.strip().split(";")
        if len(partes) != 3 or not partes[0].isdigit():
            continue
        n = int(partes[0])
        pi = float(partes[1])
        t_ms = float(partes[2])
        resultados[n] = (pi, t_ms)
    if not resultados:
        raise RuntimeError("No se pudo interpretar salida Java:\n" + proc.stdout + proc.stderr)
    return resultados


def main() -> None:
    java = ejecutar_java()

    filas = []
    for n in TAMANOS:
        pi_py, t_py = medir_python(n, repeticiones=3)
        if n not in java:
            raise RuntimeError(f"Java no reporto N={n}")
        pi_java, t_java = java[n]

        # Verificacion de igualdad exacta
        if pi_py != pi_java:
            raise SystemExit(
                f"ERROR: pi difiere para N={n}: Python={pi_py!r} Java={pi_java!r}"
            )

        error = abs(math.pi - pi_py)
        filas.append((n, pi_py, error, t_py, t_java))

    # Imprimir tabla Markdown
    print("| N | π estimado | Error | Tiempo Python (ms) | Tiempo Java (ms) |")
    print("|---:|---:|---:|---:|---:|")
    for n, pi_est, error, t_py, t_java in filas:
        print(
            f"| {n} | {pi_est:.6f} | {error:.6f} | {t_py:.3f} | {t_java:.3f} |"
        )

    # Confirmacion explicita en stderr-like via comentario (no necesario, pero util)
    # Verificacion ya hecha arriba por excepcion.


if __name__ == "__main__":
    main()
