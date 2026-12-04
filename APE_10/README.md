# APE_10 — Análisis y generación de 9 distribuciones de probabilidad con Aceptación-Rechazo

## 1. Descripción del proyecto

**APE_10** es una práctica de simulación computacional en Python cuyo objetivo es generar y analizar nueve distribuciones de probabilidad —Uniforme, Beta, Erlang, Triangular, Exponencial, Gamma, Poisson, Johnson SU y Normal— mediante el algoritmo de **Aceptación-Rechazo**.

El sistema busca resolver dos problemas concretos:

1. Generar muestras de distintas distribuciones continuas y discretas usando un mismo esquema de aceptación-rechazo, sin depender exclusivamente de generadores directos.
2. Comparar el comportamiento experimental de las muestras con los valores teóricos poblacionales de cada distribución, verificando tanto los estadísticos como la eficiencia del algoritmo.

Las funcionalidades principales son:

- Generación de exactamente `N = 10 000` muestras aceptadas para cada distribución.
- Uso de una semilla base `42` para garantizar reproducibilidad.
- Implementación de Aceptación-Rechazo para variables continuas y discretas.
- Cálculo de media, varianza y desviación estándar muestrales.
- Comparación contra media, varianza y desviación estándar teóricas.
- Cálculo de la tasa de aceptación experimental, la eficiencia teórica del envolvente y la diferencia frente a una referencia del `50 %`.
- Impresión de tablas comparativas formateadas con `pandas`.
- Generación y guardado de nueve gráficos individuales en formato PNG.
- Visualización de las nueve gráficas en una única ventana de `matplotlib` cuando el backend es interactivo.
- Exportación de un resumen completo de resultados a CSV.

### Funcionamiento general

El programa se ejecuta desde `main.py`, que construye las tres capas del patrón **Modelo - Vista - Controlador (MVC)**. El controlador recorre las nueve distribuciones en orden y solicita al modelo la simulación de cada una. Para cada distribución, el modelo:

1. Define el dominio de interés y obtiene el máximo `M` de la función de densidad o masa.
2. Genera candidatos `(X, Y)` con propuesta uniforme sobre el dominio y el envolvente `[0, M]`.
3. Acepta un candidato cuando `Y <= f(X)` y repite el proceso hasta obtener exactamente `N` muestras aceptadas.
4. Calcula los estadísticos experimentales, la tasa de aceptación y los puntos de la curva teórica PDF/PMF.

Finalmente, la vista imprime las tablas, guarda los archivos y presenta el panel conjunto de gráficas.

### Distribuciones y parámetros

| Distribución | Tipo | Parámetros |
|---|---|---|
| Uniforme | Continua | `a = 0`, `b = 10` |
| Beta | Continua | `α = 2`, `β = 5` |
| Erlang | Continua | `k = 3`, `λ = 1` |
| Triangular | Continua | `a = 0`, `c = 5`, `b = 10` |
| Exponencial | Continua | `λ = 1` |
| Gamma | Continua | `α = 2`, `θ = 2` |
| Poisson | Discreta | `λ = 4` |
| Johnson SU | Continua | `γ = 0`, `δ = 1`, `ξ = 0`, `λ = 1` |
| Normal | Continua | `μ = 0`, `σ = 1` |

Para las distribuciones de soporte infinito se usa un dominio de interés basado en los cuantiles `1e-4` y `1 - 1e-4`, conservando aproximadamente el `99.98 %` de la probabilidad. En las distribuciones no negativas, el límite inferior del dominio se fija en `0`.

### Aceptación-Rechazo y eficiencia

Para variables continuas, el algoritmo usa:

```text
X ~ Uniforme(a, b)
Y ~ Uniforme(0, M)
Aceptar X si Y <= f(X)
```

donde `M` es el máximo de la PDF en el dominio `[a, b]`.

Para variables discretas, `X` se selecciona uniformemente entre los enteros del dominio y se acepta cuando `Y <= p(X)`, con `Y ~ Uniforme(0, M)` y `M` el máximo de la PMF.

La eficiencia teórica del envolvente rectangular se calcula como:

```text
Continua:   eficiencia = masa_dominio / (M × ancho) × 100
Discreta:   eficiencia = masa_dominio / (M × cantidad_enteros) × 100
```

La tabla de resultados incluye también una columna de **referencia del `50 %`** y la diferencia en puntos porcentuales. La eficiencia teórica real depende de la forma de cada PDF/PMF y de su `M`, por lo que no necesariamente coincide con el `50 %`.

## 2. Tecnologías utilizadas

| Tecnología | Versión mínima declarada | Función en el proyecto |
|---|---:|---|
| Python | 3.10+ | Lenguaje principal de la aplicación y de la arquitectura MVC. |
| NumPy | 2.0 | Generación de números aleatorios, arreglos, medias, varianzas y evaluaciones vectorizadas. |
| SciPy | 1.14 | Distribuciones `scipy.stats`, PDF/PMF, CDF, cuantiles, momentos teóricos y optimización del máximo de densidad. |
| pandas | 2.2 | Construcción de tablas comparativas en consola y exportación del resumen a CSV. |
| Matplotlib | 3.9 | Generación de histogramas, curvas teóricas, líneas de media y panel de nueve gráficas. |
| `venv` + `pip` | Incluidos con Python | Creación del entorno virtual e instalación de dependencias. |
| Git | Opcional | Control de versiones del repositorio que contiene la práctica. |

Además, el código utiliza módulos de la biblioteca estándar:

- `dataclasses`: definición de estructuras inmutables para resultados y especificaciones.
- `pathlib`: manejo de rutas de salida.
- `typing`: anotaciones de tipos.
- `functools.cached_property`: cálculo perezoso y reutilización de valores como `M` y la masa del dominio.

El proyecto **no utiliza** framework web, servidor HTTP, frontend JavaScript, base de datos ni variables de entorno. La arquitectura MVC está implementada manualmente mediante paquetes de Python.

Versiones verificadas durante el desarrollo: Python `3.14.4`, NumPy `2.5.3`, SciPy `1.18.1`, pandas `3.1.1` y Matplotlib `3.11.2`. Las versiones mínimas reales del proyecto están declaradas en `requirements.txt`.

## 3. Instalación y configuración

### 3.1 Requisitos previos

- Python 3.10 o superior.
- `pip` disponible en el entorno de Python.
- Terminal o línea de comandos.
- Opcional: un backend gráfico interactivo de Matplotlib, como Qt o Tk, para visualizar la ventana con las nueve gráficas.

No se requiere base de datos, servidor, archivo `.env` ni credenciales.

### 3.2 Obtener el proyecto

Descarga o clona el repositorio que contiene esta práctica y entra en la carpeta `APE_10`:

```bash
cd ruta/donde/esta/el/repositorio/APE_10
```

### 3.3 Crear e instalar el entorno virtual

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Verificación rápida de dependencias:

```bash
python -c "import numpy, scipy, pandas, matplotlib; print('Dependencias OK')"
```

### 3.4 Configuración adicional

- No existen archivos `.env`, plantillas de configuración ni conexiones a base de datos.
- El tamaño de muestra `N = 10 000` y la semilla `42` están definidos directamente en `main.py`.
- La carpeta `resultados/` se crea automáticamente si no existe al ejecutar la vista.
- Cada distribución usa la semilla base más su índice: `42, 43, ..., 50`. Esto mantiene la reproducibilidad y evita reutilizar exactamente la misma secuencia aleatoria entre distribuciones.

Para cambiar el tamaño de muestra o la semilla sin modificar el modelo, edita la instanciación en `main.py`:

```python
modelo = ModeloDistribuciones(n=10_000, semilla=42)
```

## 4. Uso y ejecución del proyecto

### 4.1 Ejecución estándar

Desde la carpeta `APE_10`, con el entorno virtual activado:

```bash
python main.py
```

El programa realiza las siguientes acciones:

1. Imprime el encabezado general y el progreso de las nueve distribuciones.
2. Genera `N = 10 000` muestras aceptadas por distribución.
3. Muestra dos tablas comparativas en consola:
   - Estadísticos experimentales frente a teóricos.
   - Tasa de aceptación experimental, eficiencia teórica del envolvente, referencia del `50 %` y diferencia en puntos porcentuales.
4. Guarda nueve gráficos PNG individuales en `resultados/`.
5. Exporta `resultados/resumen_distribuciones.csv`.
6. Abre una única ventana con un panel `3 × 3` que contiene las nueve gráficas, si el backend de Matplotlib es interactivo.
7. Muestra el resumen final de archivos generados.

No existen frontend, backend ni puertos de red. La interacción es por consola y, opcionalmente, por la ventana de Matplotlib.

### 4.2 Ejecución sin interfaz gráfica

En servidores, contenedores o entornos sin pantalla puede usarse el backend `Agg`:

```bash
MPLBACKEND=Agg python main.py
```

En este modo el programa no abre la ventana conjunta, pero guarda igualmente los nueve PNG individuales y el CSV.

### 4.3 Archivos generados

La ejecución genera los siguientes archivos dentro de `resultados/`:

```text
01_uniforme.png
02_beta.png
03_erlang.png
04_triangular.png
05_exponencial.png
06_gamma.png
07_poisson.png
08_johnson_su.png
09_normal.png
resumen_distribuciones.csv
```

Cada PNG incluye:

- Histograma normalizado de la muestra aceptada.
- Curva PDF teórica para distribuciones continuas o PMF teórica para Poisson.
- Línea vertical de la media experimental.
- Línea vertical de la media teórica.
- Título, ejes, leyenda y cuadrícula.

### 4.4 Verificación de resultados

Para comprobar que las nueve distribuciones generaron exactamente `10 000` muestras aceptadas y revisar el resumen:

```bash
python - <<'PY'
import pandas as pd

df = pd.read_csv("resultados/resumen_distribuciones.csv")
columnas = ["distribucion", "n_aceptados", "intentos", "tasa_aceptacion_pct"]
print(df[columnas].to_string(index=False))
assert (df["n_aceptados"] == 10_000).all(), "Alguna distribución no tiene N=10000"
print("\nVerificación correcta: 9 distribuciones con N = 10 000")
PY
```

También se puede comprobar la existencia de las salidas:

```bash
ls resultados
```

El proyecto no incluye una suite de pruebas automatizadas; la verificación se realiza ejecutando el programa y validando las tablas y los archivos generados.

## 5. Estructura del proyecto

```text
APE_10/
├── controller/
│   ├── __init__.py
│   └── simulacion_controller.py
├── model/
│   ├── __init__.py
│   ├── aceptacion_rechazo.py
│   ├── distribuciones.py
│   ├── estadisticas.py
│   └── modelo.py
├── view/
│   ├── __init__.py
│   └── consola_graficas_view.py
├── resultados/
│   ├── 01_uniforme.png
│   ├── 02_beta.png
│   ├── 03_erlang.png
│   ├── 04_triangular.png
│   ├── 05_exponencial.png
│   ├── 06_gamma.png
│   ├── 07_poisson.png
│   ├── 08_johnson_su.png
│   ├── 09_normal.png
│   └── resumen_distribuciones.csv
├── main.py
├── requirements.txt
└── README.md
```

Los directorios `__pycache__/` y los archivos `.pyc` pueden aparecer tras ejecutar el proyecto; son generados automáticamente por Python y no forman parte de la estructura fuente.

### Responsabilidad de cada carpeta y módulo

| Ruta | Responsabilidad |
|---|---|
| `main.py` | Punto de entrada. Construye el modelo, la vista y el controlador, y ejecuta la simulación. |
| `model/` | Contiene toda la lógica matemática y estadística, sin impresión ni gráficas. |
| `model/distribuciones.py` | Define las nueve distribuciones, sus parámetros, dominios de interés, máximo `M`, masa del dominio, eficiencia teórica y puntos de las curvas PDF/PMF. |
| `model/aceptacion_rechazo.py` | Implementa el algoritmo de Aceptación-Rechazo para variables continuas y discretas, contabilizando intentos y muestras aceptadas. |
| `model/estadisticas.py` | Define el DTO `ResultadoDistribucion` y calcula media, varianza, desviación estándar y errores porcentuales. |
| `model/modelo.py` | Fachada del modelo: configura `N` y la semilla, crea las distribuciones y coordina muestreo y cálculo de resultados. |
| `view/` | Contiene exclusivamente la presentación de resultados. |
| `view/consola_graficas_view.py` | Imprime tablas con pandas, guarda los nueve PNG, exporta el CSV y muestra el panel conjunto de gráficas. |
| `controller/` | Orquesta el flujo secuencial entre modelo y vista. |
| `controller/simulacion_controller.py` | Recorre las distribuciones, solicita simulaciones al modelo, presenta tablas y dispara la generación de archivos y la ventana gráfica. |
| `resultados/` | Carpeta de salida para gráficos PNG y el resumen CSV. Se crea automáticamente si no existe. |
| `requirements.txt` | Declara las dependencias externas y sus versiones mínimas. |

### Organización de la arquitectura

El proyecto aplica el patrón **Modelo - Vista - Controlador** con dependencias unidireccionales:

```text
main.py
   ├── crea ModeloDistribuciones      (model/)
   ├── crea ConsolaGraficasView       (view/)
   └── crea SimulacionController      (controller/)
             ├── usa el modelo para generar datos
             └── usa la vista para presentar y exportar
```

- **Modelo:** no conoce la consola ni Matplotlib; devuelve objetos `ResultadoDistribucion` con muestras, métricas y curvas.
- **Vista:** no calcula estadísticos; solo formatea, grafica y exporta los datos recibidos.
- **Controlador:** no implementa matemáticas ni formato de presentación; únicamente coordina el orden de ejecución.
- **Punto de entrada:** `main.py` es el único lugar donde se ensamblan las tres capas.

La lógica principal del sistema se encuentra en `model/modelo.py`, `model/aceptacion_rechazo.py` y `model/distribuciones.py`. La presentación y los archivos de salida se gestionan en `view/consola_graficas_view.py`, mientras que la orquestación completa está en `controller/simulacion_controller.py`.
