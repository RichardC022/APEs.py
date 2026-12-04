# APE_8 - Generación de variables aleatorias por Transformada Inversa

Práctica de **simulación estocástica** para generar variables aleatorias
exponenciales a partir de uniformes U(0, 1) mediante el método de
**transformada inversa**, con implementación en Python (MVC) y en Java (MVC).

Se generan `N = 10 000` uniformes con la semilla fija `42` y se transforma cada
observación mediante:

```
X = -ln(1 - U) / λ,    λ > 0
```

La distribución exponencial de tasa `λ` tiene media `1/λ` y varianza `1/λ²`.
Se evalúan las tasas `λ ∈ {0.5, 1.0, 2.0}` y se comparan los valores
experimentales con los teóricos mediante el error porcentual absoluto.

## 1. Estructura del proyecto

```
APE_8/
├── python_mvc/                        # Implementación Python (MVC)
│   ├── models/
│   │   ├── __init__.py
│   │   └── transformada_model.py      # Uniformes, transformada y métricas
│   ├── views/
│   │   ├── __init__.py
│   │   └── consola_graficas_view.py   # Tablas pandas y gráficas PNG
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── simulacion_controller.py   # Orquesta los 5 experimentos
│   ├── resultados/                    # Se crea al ejecutar (PNG)
│   └── main.py                        # Punto de entrada
├── java_mvc/                          # Implementación Java (MVC)
│   ├── model/
│   │   ├── TransformadaModel.java
│   │   ├── ResultadoEstadistico.java  # Registro DTO de cada tasa
│   │   └── ResumenUniforme.java       # Registro DTO de los uniformes
│   ├── view/ConsolaView.java          # Tablas e histograma ASCII
│   ├── controller/SimulacionController.java
│   ├── out/                           # Clases compiladas (.class)
│   └── Main.java                      # Punto de entrada
└── README.md
```

La arquitectura **Modelo - Vista - Controlador** se respeta así:

- **Modelo:** `python_mvc/models/transformada_model.py` y los tres archivos de
  `java_mvc/model/`. Genera datos y calcula métricas; no imprime ni grafica.
- **Vista:** `python_mvc/views/consola_graficas_view.py` y
  `java_mvc/view/ConsolaView.java`. Solo formatea y muestra los datos que ya
  recibe calculados; no calcula estadísticos.
- **Controlador:** `python_mvc/controllers/simulacion_controller.py` y
  `java_mvc/controller/SimulacionController.java`. Ejecuta los cinco
  experimentos en orden y conecta modelo con vista.
- **Puntos de entrada:** `python_mvc/main.py` y `java_mvc/Main.java`.

## 2. Requisitos

- Python 3.10 o superior.
- Java JDK 17 o superior (`javac` y `java` en el PATH).
- Dependencias de Python: `numpy`, `pandas`, `matplotlib`.
- Un backend interactivo de matplotlib (por ejemplo, Qt o Tk) para abrir la
  ventana de gráficas.

## 3. Instalación de dependencias

### Linux / macOS

```bash
cd APE_8
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install numpy pandas matplotlib
```

Si ya existe un entorno virtual en la carpeta padre (`../.venv`), también puede
activarse y usarse:

```bash
source ../.venv/bin/activate
pip install numpy pandas matplotlib
```

### Windows (PowerShell)

```powershell
cd APE_8
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install numpy pandas matplotlib
```

Verificación rápida:

```bash
python -c "import numpy, pandas, matplotlib; print('OK')"
javac -version
java -version
```

## 4. Ejecución

Todos los comandos se ejecutan **desde la carpeta `APE_8`**. Si en tu sistema el
intérprete de Python se llama `python3`, usa `python3` en lugar de `python`.

### 4.1 Simulación en Python

```bash
python python_mvc/main.py
```

Este comando:

1. Genera 10 000 uniformes con `numpy.random.default_rng(42)` y muestra los
   primeros 10 valores, el total de datos y sus estadísticos (tabla `pandas`).
2. Aplica la transformada inversa para `λ = 0.5` y muestra sus primeros 10
   valores y estadísticos.
3. Repite el paso anterior para `λ = 1.0` y `λ = 2.0`.
4. Imprime la tabla comparativa final de las tres tasas.
5. Guarda tres gráficas en `python_mvc/resultados/` y abre una única ventana con
   las cinco gráficas juntas; el programa termina cuando cierras esa ventana.

La tabla final se ve así (los valores pueden variar según la biblioteca):

```
       λ  Media exp.  Media teórica  Error media (%)  Var. exp.  Var. teórica  Error var. (%)
0.500000    1.987719       2.000000         0.614071   4.065129      4.000000        1.628231
1.000000    0.993859       1.000000         0.614071   1.016282      1.000000        1.628231
2.000000    0.496930       0.500000         0.614071   0.254071      0.250000        1.628231
```

### 4.2 Simulación en Java

```bash
javac -encoding UTF-8 -d java_mvc/out java_mvc/Main.java \
    java_mvc/model/*.java java_mvc/view/*.java java_mvc/controller/*.java
java -cp java_mvc/out Main
```

Este comando muestra en consola los primeros 10 valores de `U` y de `X` para
cada tasa, la tabla alineada con `System.out.printf` y un histograma ASCII de
la distribución exponencial con `λ = 0.5`. Java no escribe archivos de salida.

La tabla comparativa en Java usa este formato:

```
     λ |   Media exp. |   Media teó. |  Err. media % |     Var. exp. |     Var. teó. |    Err. var %
   0.5 |     2.011358 |     2.000000 |      0.567924 |      3.962858 |      4.000000 |      0.928552
   1.0 |     1.005679 |     1.000000 |      0.567924 |      0.990714 |      1.000000 |      0.928552
   2.0 |     0.502840 |     0.500000 |      0.567924 |      0.247679 |      0.250000 |      0.928552
```

## 5. Detalles de la implementación

- **Uniformes:** `N = 10 000` en el intervalo abierto `(0, 1)`, semilla `42`.
  Python usa `default_rng(42)` (PCG64) y Java usa `new Random(42)`; las
  secuencias no son idénticas entre lenguajes, pero sí reproducibles en cada
  uno y estadísticamente equivalentes.
- **Transformada:** `X = -ln(1 - U) / λ`. El modelo valida que `λ` sea finito
  y mayor que cero; si no, lanza `ValueError` (Python) o
  `IllegalArgumentException` (Java).
- **Estadísticos:** media aritmética y varianza muestral con corrección de
  Bessel (`ddof = 1`). Referencias: `E[U] = 1/2`, `Var[U] = 1/12`,
  `E[X] = 1/λ`, `Var[X] = 1/λ²`.
- **Error porcentual:** `|experimental - teórico| / |teórico| × 100`.
- **Cinco experimentos:** (1) uniformes, (2) `λ = 0.5`, (3) `λ = 1.0`,
  (4) `λ = 2.0` y (5) comparación final más visualización.
- **DTO:** Java encapsula cada resultado en los registros inmutables
  `ResultadoEstadistico` y `ResumenUniforme`; Python usa `dataclass` equivalentes.
- La misma muestra de `U` se reutiliza para las tres tasas, de modo que
  `X(λ₂) = X(λ₁) · λ₁/λ₂`: por eso los errores porcentuales coinciden entre
  tasas y cambian solo la escala de la distribución.

## 6. Archivos generados

La vista Python crea la carpeta `python_mvc/resultados/` y guarda:

- `histograma_uniforme.png`: histograma normalizado (`density=True`) de `U`
  con la recta teórica `f(u) = 1`.
- `histograma_x_lambda_0.5.png`: histograma normalizado de `X` para `λ = 0.5`
  con la curva `f(x) = λ·e^(-λx)`.
- `comparativa_lambdas.png`: tres subplots con la densidad teórica y el
  histograma de cada tasa `λ ∈ {0.5, 1.0, 2.0}`.

Además de esos archivos, la ejecución abre una sola ventana de matplotlib con
las cinco gráficas: arriba el histograma de `U` y el de `X(λ=0.5)`, y abajo los
tres histogramas de `λ ∈ {0.5, 1.0, 2.0}`.

La versión Java únicamente genera salida en consola; no escribe archivos.

## 7. Interpretación de resultados

- Con `N = 10 000`, la media y la varianza experimentales suelen quedar a menos
  del 2 % de sus valores teóricos en ambos lenguajes.
- Al duplicar `λ`, la media se divide entre dos y la varianza entre cuatro:
  `2 → 1 → 0.5` y `4 → 1 → 0.25` para las tasas `0.5, 1.0, 2.0`.
- El histograma de `X` decrece desde `f(0) = λ` y se concentra cerca de cero a
  medida que aumenta `λ`, tal como predicen la densidad y la media teórica.
- El histograma de `U` debe ser aproximadamente plano en altura `1`.

## 8. Solución de problemas

- `ModuleNotFoundError: No module named 'models'`: ejecuta el comando desde
  `APE_8`, no desde `APE_8/python_mvc`.
- `ModuleNotFoundError: No module named 'pandas'`: instala dependencias con
  `pip install numpy pandas matplotlib` dentro del entorno virtual activo.
- `ClassNotFoundException` o `class file has wrong version`: vuelve a compilar
  con el comando `javac -d java_mvc/out ...` y ejecuta con
  `java -cp java_mvc/out Main`.
- `ValueError: La tasa λ debe ser un número finito mayor que cero`: es la
  validación requerida; revisa que `λ > 0` antes de transformar.
- Si no aparece la ventana de gráficas, verifica que matplotlib esté usando un
  backend interactivo (`python -c "import matplotlib; print(matplotlib.get_backend())"`
  debe mostrar, por ejemplo, `qtagg` o `tkagg`). Las imágenes también quedan
  guardadas en `python_mvc/resultados/`.
