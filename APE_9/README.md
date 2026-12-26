# APE_9 — Generación de variables aleatorias por Aceptación-Rechazo de Von Neumann (MVC)

## 1. Descripción del proyecto

Aplicación de línea de comandos en Python que simula la **generación de variables aleatorias mediante el método de aceptación-rechazo de Von Neumann** para dos distribuciones de probabilidad definidas en el intervalo `[0, 1]`.

**Problema que resuelve:** permite visualizar y verificar experimentalmente cómo el algoritmo de aceptación-rechazo genera muestras que siguen una densidad objetivo `f(x)`, usando una distribución propuesta `g(x)` y una constante de envolvente `M` tal que `f(x) <= M * g(x)`.

**Distribuciones soportadas:**

| Opción | Distribución | `f(x)` | `g(x)` | `M` | Eficiencia teórica |
|---|---|---|---|---:|---:|
| 1 | Principal | `2x` | `1` (Uniforme) | `2` | `50.00%` |
| 2 | Complementaria | `3x^2` | `1` (Uniforme) | `3` | `33.33%` |

**Funcionalidades principales:**

- Implementa el algoritmo de aceptación-rechazo con NumPy:
  - genera candidatos `X ~ U(0, 1)` y `U ~ U(0, 1)`,
  - calcula la razón `R = f(X) / (M * g(X))`,
  - acepta la muestra cuando `U <= R`.
- Ejecuta simulaciones para `N = 1000`, `5000` y `10000` candidatos.
- Guarda los pares `(X, U)` aceptados y rechazados, junto con los contadores `NA` (aceptados) y `NR` (rechazados).
- Calcula la eficiencia experimental: `E = (NA / N) * 100`.
- Imprime en consola una tabla comparativa por tamaño de muestra.
- Muestra en una sola ventana de Matplotlib:
  - **Fila superior:** histograma normalizado (`density=True`) de los valores aceptados superpuesto con la curva teórica `f(x)`, para cada `N`.
  - **Fila inferior:** diagrama de dispersión con puntos aceptados (verde) y rechazados (rojo) bajo la envolvente `M*g(x)` y la curva `f(x)`, para cada `N`.
- Menú interactivo en consola para elegir la distribución o salir.
- Manejo básico de errores en el menú y validación de parámetros.

El código sigue el patrón **Modelo-Vista-Controlador (MVC)**.

## 2. Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal de la aplicación |
| [NumPy](requirements.txt) | Generación de números aleatorios y cálculo vectorizado del algoritmo |
| [Matplotlib](requirements.txt) | Histogramas, curvas teóricas y gráficos de dispersión en una sola ventana |

No se utilizan frameworks web, bases de datos ni servicios externos. Las dependencias se declaran en `requirements.txt`.

## 3. Instalación y configuración

**Requisitos previos:**

- Python 3.10 o superior (`python3 --version`)
- `pip` y `venv`

**Pasos (Linux/macOS):**

```bash
cd APE_9
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Pasos (Windows PowerShell):**

```powershell
cd APE_9
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Configuración:**

- No se requieren variables de entorno, archivos `.env` ni credenciales.
- No hay base de datos.
- La semilla del generador aleatorio se define en `main.py` (`AceptacionRechazoModel(semilla=42)`) para obtener resultados reproducibles; puede cambiarse o establecerse en `None` para comportamiento aleatorio.

## 4. Uso y ejecución

**Ejecución principal:**

```bash
python3 main.py
```

Al iniciar, se muestra el menú:

```text
=== Método de Aceptación-Rechazo de Von Neumann ===
1) Ejecutar simulación Principal: f(x) = 2x
2) Ejecutar simulación Complementaria: f(x) = 3x^2
3) Salir
```

Al seleccionar la opción `1` o `2`, el programa:

1. Ejecuta las simulaciones para `N = 1000`, `5000` y `10000`.
2. Imprime en consola una tabla con las columnas: `N (Candidatos)`, `Aceptados`, `Rechazados`, `Eficiencia Exp. (%)`, `Eficiencia Teórica (%)`.
3. Abre una ventana de Matplotlib con 2 filas × 3 columnas (una columna por `N`), ajustada automáticamente con `constrained_layout=True`.

Para salir, seleccionar la opción `3`. Las opciones inválidas se informan sin terminar el programa.

**Ejemplo de salida en consola (valores aproximados):**

```text
Distribución: Principal: f(x) = 2x
Eficiencia teórica: 50.00%
--------------------------------------------------------------------------------------
 N (Candidatos)    Aceptados   Rechazados  Eficiencia Exp. (%)   Eficiencia Teórica (%)
--------------------------------------------------------------------------------------
          1,000          ...          ...                  ...                    50.00
          5,000          ...          ...                  ...                    50.00
         10,000          ...          ...                  ...                    50.00
--------------------------------------------------------------------------------------
```

## 5. Estructura del proyecto

```text
APE_9/
├── main.py           # Punto de entrada: menú de consola y arranque del MVC
├── model.py          # Modelo: distribuciones, algoritmo A-R y cálculo de eficiencia
├── view.py           # Vista: tabla en consola y gráficas Matplotlib
├── controller.py     # Controlador: coordina simulaciones y presentación
├── requirements.txt  # Dependencias del proyecto (numpy, matplotlib)
└── README.md         # Documentación del proyecto
```

**Responsabilidades por capa:**

- `model.py` — define `Distribucion` y `ResultadoSimulacion`; implementa `AceptacionRechazoModel` con el método de aceptación-rechazo (`X ~ U(0,1)`, `U ~ U(0,1)`, `R = f(X)/(M*g(X))`, aceptación si `U <= R`), contadores y eficiencia experimental.
- `view.py` — `ConsolaVista` imprime la tabla formateada y genera la ventana única con `plt.subplots(2, 3, constrained_layout=True)`: histogramas normalizados + curva `f(x)` arriba y dispersión aceptados/rechazados + envolvente abajo.
- `controller.py` — `SimulacionController` ejecuta las simulaciones para `N = 1000, 5000, 10000` sobre la distribución seleccionada y entrega los resultados a la vista.
- `main.py` — muestra el menú, valida la opción del usuario y lanza el controlador; captura errores de ejecución para evitar cierres inesperados.
