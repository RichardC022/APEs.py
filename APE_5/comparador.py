import argparse
import csv
from pathlib import Path


def leer_csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        raise FileNotFoundError(f"No existe el archivo: {ruta}")

    with ruta.open("r", newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        requeridas = {"n", "X", "U"}
        if not requeridas.issubset(lector.fieldnames or []):
            raise ValueError(
                f"El CSV {ruta} debe tener las columnas n, X, U. "
                f"Encontradas: {lector.fieldnames}"
            )
        return [
            {"n": int(fila["n"]), "x": int(fila["X"]), "u": float(fila["U"])}
            for fila in lector
        ]


def main() -> None:
    base = Path(__file__).resolve().parent

    parser = argparse.ArgumentParser(
        description="Compara resultados_python.csv y resultados_java.csv."
    )
    parser.add_argument(
        "--python", type=Path, default=base / "resultados_python.csv",
        help="ruta del CSV generado por Python",
    )
    parser.add_argument(
        "--java", type=Path, default=base / "resultados_java.csv",
        help="ruta del CSV generado por Java",
    )
    args = parser.parse_args()

    try:
        datos_python = leer_csv(args.python)
        datos_java = leer_csv(args.java)
    except (FileNotFoundError, ValueError) as error:
        print(f"ERROR: {error}")
        raise SystemExit(1)

    print("=" * 96)
    print("COMPARACIÓN DE LAS PRIMERAS 20 OBSERVACIONES")
    print("=" * 96)
    print(
        f"{'n':>5} | {'X_Python':>12} | {'U_Python':>18} | "
        f"{'X_Java':>12} | {'U_Java':>18} | {'Dif_U':>12}"
    )
    print("-" * 96)

    n_comparado = min(len(datos_python), len(datos_java), 20)
    for i in range(n_comparado):
        py = datos_python[i]
        java = datos_java[i]
        diferencia = py["u"] - java["u"]
        print(
            f"{py['n']:>5} | {py['x']:>12} | {py['u']:>18.12f} | "
            f"{java['x']:>12} | {java['u']:>18.12f} | {diferencia:>12.3e}"
        )

    print("=" * 96)
    print("RESUMEN")
    print("=" * 96)
    print(f"  filas Python        = {len(datos_python)}")
    print(f"  filas Java          = {len(datos_java)}")

    total = min(len(datos_python), len(datos_java))
    diferencias_x = [
        i for i in range(total) if datos_python[i]["x"] != datos_java[i]["x"]
    ]
    diferencias_u = [
        abs(datos_python[i]["u"] - datos_java[i]["u"]) for i in range(total)
    ]
    max_diferencia_u = max(diferencias_u) if diferencias_u else 0.0

    print(f"  valores X distintos = {len(diferencias_x)}")
    print(f"  máxima |U_py-U_java| = {max_diferencia_u:.3e}")

    secuencias_iguales = (
        len(datos_python) == len(datos_java)
        and not diferencias_x
        and max_diferencia_u <= 1e-15
    )
    print(
        "  resultado           = "
        + ("SECUENCIAS IDÉNTICAS" if secuencias_iguales else "HAY DIFERENCIAS")
    )

    if len(datos_python) != len(datos_java):
        print(
            "  advertencia         = las cantidades de filas no coinciden; "
            f"se compararon {total} filas."
        )

    if not secuencias_iguales:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
