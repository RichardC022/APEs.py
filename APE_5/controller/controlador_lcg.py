import csv
from pathlib import Path

from model.analisis_lcg import analizar_secuencia, comparar_secuencias
from model.generador_lcg import GeneradorLCG
from model.registro_lcg import RegistroLCG
from view.vista_lcg import VistaLCG


class ControladorLCG:
    """Orquesta la generación, el análisis, la exportación y la visualización."""

    def __init__(
        self,
        cantidad: int = 10000,
        semilla_base: int = 12345,
        semilla_alterna: int = 67890,
        mostrar_graficas: bool = True,
    ):
        self.cantidad = cantidad
        self.semilla_base = semilla_base
        self.semilla_alterna = semilla_alterna
        self.mostrar_graficas = mostrar_graficas

        self.dir_base = Path(__file__).resolve().parent.parent
        self.vista = VistaLCG(self.dir_base / "graficas")

    def ejecutar(self, comparar: bool = True) -> bool:
        try:
            self.vista.mostrar_encabezado(
                self.cantidad, self.semilla_base, self.semilla_alterna
            )

            registros1, analisis1 = self._correr(self.semilla_base)

            if not comparar:
                return True

            registros2, analisis2 = self._correr(self.semilla_alterna)

            us1 = [registro.u for registro in registros1]
            us2 = [registro.u for registro in registros2]
            comparacion = comparar_secuencias(us1, us2)
            self.vista.mostrar_comparacion(
                self.semilla_base, self.semilla_alterna, comparacion
            )

            if self.mostrar_graficas:
                ruta = self.vista.graficar_comparacion(
                    registros1, registros2,
                    self.semilla_base, self.semilla_alterna,
                )
                self.vista.mostrar_mensaje(f"\nGráfica comparativa guardada en: {ruta}")

            return True
        except (ValueError, OSError) as error:
            self.vista.mostrar_error(str(error))
            return False

    def _correr(self, semilla: int) -> tuple[list[RegistroLCG], dict]:
        generador = GeneradorLCG(semilla)
        registros = generador.generar(self.cantidad)
        analisis = analizar_secuencia(registros, generador.parametros)

        ruta_csv = self._ruta_csv(semilla)
        self._exportar_csv(ruta_csv, registros)
        self.vista.mostrar_resumen(semilla, ruta_csv, analisis)

        if self.mostrar_graficas:
            ruta_grafica = self.vista.graficar_secuencia(registros, semilla)
            self.vista.mostrar_mensaje(f"Gráfica guardada en: {ruta_grafica}")

        return registros, analisis

    def _ruta_csv(self, semilla: int) -> Path:
        if semilla == self.semilla_base:
            return self.dir_base / "resultados_python.csv"
        return self.dir_base / f"resultados_python_semilla_{semilla}.csv"

    @staticmethod
    def _exportar_csv(ruta: Path, registros: list[RegistroLCG]) -> None:
        with ruta.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["n", "X", "U"])
            for registro in registros:
                escritor.writerow(registro.a_fila_csv())
