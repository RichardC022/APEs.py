# APE_7 - Estimación de π con el Método de Monte Carlo

Práctica de **Simulación por Monte Carlo** para estimar el valor de π, con
implementación en Python (MVC) y en Java (MVC), más un comparador que consolida
los resultados de ambos lenguajes en una sola tabla.

El método genera `N` puntos aleatorios en el cuadrado unitario `[0, 1]²` y
cuenta cuántos caen dentro del cuarto de círculo `x² + y² ≤ 1` (`Nc`). La
estimación es:

```
π ≈ 4 · (Nc / N)
```

## 1. Estructura del proyecto

```
APE_7/
├── python_mvc/                    # Implementación Python (MVC)
│   ├── __init__.py
│   ├── model/
│   │   ├── __init__.py
│   │   └── montecarlo_model.py    # LCG + lógica de simulación + valor real
│   ├── view/
│   │   ├── __init__.py
│   │   └── consola_vista.py       # Tablas en consola y gráficas
│   ├── controller/
│   │   ├── __init__.py
│   │   └── simulacion_controller.py  # Orquesta modelo, vista y CSV
│   ├── graficas/                  # Se crea al ejecutar (PNG)
│   ├── resultados_python.csv      # Se genera al ejecutar
│   └── main.py                    # Punto de entrada
├── java_mvc/                      # Implementación Java (MVC)
│   ├── model/MonteCarloModel.java
│   ├── model/LCG.java             # Mismo generador que Python
│   ├── view/ConsolaVista.java
│   ├── controller/SimulacionController.java
│   ├── out/                       # Clases compiladas (.class)
│   ├── resultados_java.csv        # Se genera al ejecutar
│   └── Main.java                  # Punto de entrada
├── comparador_mvc.py              # Compara los CSV de Python y Java
├── resultados_comparados.csv      # Tabla consolidada (se genera)
└── README.md
```

La arquitectura **Modelo - Vista - Controlador** se respeta así:

- **Modelo:** `python_mvc/model/montecarlo_model.py` y
  `java_mvc/model/MonteCarloModel.java` (+ `java_mvc/model/LCG.java`).
- **Vista:** `python_mvc/view/consola_vista.py` y
  `java_mvc/view/ConsolaVista.java`.
- **Controlador:** `python_mvc/controller/simulacion_controller.py` y
  `java_mvc/controller/SimulacionController.java`.
- **Puntos de entrada:** `python_mvc/main.py`, `java_mvc/Main.java` y
  `comparador_mvc.py`.

## 2. Requisitos

- Python 3.10 o superior.
- Java JDK 17 o superior (`javac` y `java` en el PATH).
- Dependencias de Python: `numpy`, `matplotlib`.

## 3. Instalación de dependencias

### Linux / macOS

```bash
cd APE_7
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install numpy matplotlib
```

Si ya existe un entorno virtual en la carpeta padre (`../.venv`), también puede
activarse y usarse:

```bash
source ../.venv/bin/activate
pip install numpy matplotlib
```

### Windows (PowerShell)

```powershell
cd APE_7
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install numpy matplotlib
```

Verificación rápida:

```bash
python -c "import numpy, matplotlib; print('OK')"
javac -version
java -version
```

## 4. Ejecución

Todos los comandos se ejecutan **desde la carpeta `APE_7`**. Si en tu sistema el
intérprete de Python se llama `python3`, usa `python3` en lugar de `python`.

### 4.1 Simulación en Python

```bash
python python_mvc/main.py
```

Opciones disponibles:

```bash
python python_mvc/main.py --semilla 2024
python python_mvc/main.py --sin-semilla
```

- `--semilla N`: usa la semilla fija `N` para reproducibilidad
  (por defecto `12345`).
- `--sin-semilla`: usa una secuencia aleatoria no reproducible.

Este comando:

1. Simula para `N = 1000, 10000, 100000, 1000000`.
2. Muestra la tabla con `N`, π estimado, valor real, error absoluto y tiempo (ms).
3. Genera las gráficas:
   - `python_mvc/graficas/dispersion_n10000.png` (puntos dentro/fuera del círculo).
   - `python_mvc/graficas/convergencia_pi_error.png` (convergencia de π y del error).
4. Exporta los resultados a `python_mvc/resultados_python.csv`.

### 4.2 Simulación en Java

```bash
javac -d java_mvc/out java_mvc/Main.java java_mvc/model/*.java \
    java_mvc/view/*.java java_mvc/controller/*.java
java -cp java_mvc/out Main
```

Opciones disponibles:

```bash
java -cp java_mvc/out Main 2024        # semilla fija
java -cp java_mvc/out Main aleatoria   # semilla aleatoria
```

Este comando muestra la tabla en consola y exporta los resultados a
`java_mvc/resultados_java.csv`.

### 4.3 Comparación Python vs Java

Después de ejecutar ambos proyectos:

```bash
python comparador_mvc.py
```

El comparador lee `python_mvc/resultados_python.csv` y
`java_mvc/resultados_java.csv`, muestra la tabla final consolidada y la exporta
a `resultados_comparados.csv`. En consola, la tabla sale con este orden de
columnas:

`N`, `π Python`, `Error Python`, `Tiempo Python (ms)`, `π Java`,
`Error Java`, `Tiempo Java (ms)`, `Valor Real`.

El CSV consolidado usa las columnas: `n`, `pi_estimado_python`,
`pi_estimado_java`, `valor_real`, `error_absoluto_python`,
`error_absoluto_java`, `tiempo_python_ms`, `tiempo_java_ms`.

Si alguno de los CSV no existe, indica que se debe ejecutar primero el proyecto
correspondiente.

## 5. Detalles de la implementación

- El cuadrado muestreado es `[0, 1]²`; la condición de acierto es `x² + y² ≤ 1`.
- La estimación es `π ≈ 4 · (aciertos / N)`.
- El valor real es `math.pi` (Python) / `Math.PI` (Java); el error absoluto es
  `|π real - π estimado|`.
- **Generador reproducible entre lenguajes:** se implementa el mismo LCG de
  64 bits en Python y Java:
  `estado_{n+1} = (6364136223846793005 · estado_n + 1442695040888963407) mod 2⁶⁴`.
  En Java el desbordamiento de `long` realiza la aritmética módulo `2⁶⁴`
  automáticamente; en Python se enmascara con `& (2⁶⁴ - 1)`. Cada número en
  `[0, 1)` se obtiene de los 53 bits altos, por lo que **ambos lenguajes
  producen exactamente la misma secuencia** y, con la misma semilla, las mismas
  estimaciones.
- El generador se reinicia con la misma semilla en cada `N`, de modo que la
  secuencia sea reproducible.
- El error típico de Monte Carlo decrece como `1/√N`, lo que se refleja como
  línea de referencia en la gráfica de convergencia.

## 6. Formato de los CSV

Ambos archivos usan la misma cabecera:

```
n,pi_estimado,valor_real,error_absoluto,tiempo_ms,dentro
```

Ejemplo (`python_mvc/resultados_python.csv`):

```
n,pi_estimado,valor_real,error_absoluto,tiempo_ms,dentro
1000,3.1040000000,3.1415926536,0.0375926536,0.454,776
10000,3.1184000000,3.1415926536,0.0231926536,4.421,7796
100000,3.1346000000,3.1415926536,0.0069926536,48.547,78365
1000000,3.1406200000,3.1415926536,0.0009726536,454.721,785155
```

## 7. Interpretación de resultados

- Al aumentar `N`, la estimación de π se acerca al valor real y el error
  absoluto tiende a disminuir.
- Los tiempos son solo orientativos y dependen del hardware.
- Como el LCG es idéntico, con la misma semilla Python y Java obtienen la misma
  estimación; la única diferencia es el tiempo de ejecución.

## 8. Solución de problemas

- **`ModuleNotFoundError`:** active el entorno virtual e instale `numpy` y
  `matplotlib`.
- **`javac: command not found`:** instale un JDK (por ejemplo,
  `sudo apt install default-jdk` en Ubuntu/Debian).
- **Gráficas sin ventana:** en Python se usa el backend `Agg`; las imágenes se
  guardan en `python_mvc/graficas/`, no se abren ventanas.
- **`No se encontró el archivo`:** ejecute primero la simulación de Python y la
  de Java antes de usar `comparador_mvc.py`.
- **Permisos en Windows:** si PowerShell bloquea la activación del entorno,
  ejecute `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
