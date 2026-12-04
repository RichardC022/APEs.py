"""Controlador que ejecuta los cinco experimentos y conecta modelo y vista."""

from __future__ import annotations

from models.transformada_model import TASAS, ResultadoTasa, TransformadaModel
from views.consola_graficas_view import ConsolaGraficasView


class SimulacionController:
    """Orquesta la generación de U, las tres tasas y la comparación final."""

    def __init__(
        self, modelo: TransformadaModel, vista: ConsolaGraficasView
    ) -> None:
        """Recibe el modelo puro y la vista ya construidos."""
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self) -> tuple[ResultadoTasa, ...]:
        """Ejecuta los 5 experimentos en orden y devuelve los resultados."""
        # Experimento 1: uniformes con semilla fija.
        self.vista.mostrar_encabezado(1, "generación de uniformes U(0, 1)")
        uniformes = self.modelo.generar_uniformes()
        resumen = self.modelo.resumen_uniforme(uniformes)
        self.vista.mostrar_uniformes(
            uniformes[:10], resumen, self.modelo.n, self.modelo.semilla
        )

        # Experimentos 2 a 4: una tasa λ por experimento.
        resultados: list[ResultadoTasa] = []
        for numero, lam in enumerate(TASAS, start=2):
            self.vista.mostrar_encabezado(
                numero, f"transformada inversa con λ = {lam:g}"
            )
            exponenciales = self.modelo.transformar_inversa(uniformes, lam)
            resultado = self.modelo.comparar(exponenciales, lam)
            resultados.append(resultado)
            self.vista.mostrar_resultado_tasa(resultado)

        # Experimento 5: comparación entre tasas y gráficas.
        self.vista.mostrar_encabezado(5, "comparación entre tasas y gráficas")
        self.vista.mostrar_tabla_comparativa(resultados)
        curva_u = self.modelo.puntos_densidad_uniforme()
        curvas_x = [
            self.modelo.puntos_densidad_exponencial(r.lam) for r in resultados
        ]
        self.vista.generar_graficas(uniformes, resultados, curva_u, curvas_x)
        return tuple(resultados)
