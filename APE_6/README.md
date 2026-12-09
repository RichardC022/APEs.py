# APE_6 - Validacion estadistica de numeros pseudoaleatorios

Practica de **Chi-cuadrado** y **Kolmogorov-Smirnov** aplicada a un generador
congruencial lineal (LCG), con implementacion en Python (MVC) y en Java, mas un
benchmark comparativo de rendimiento.

## 1. Estructura del proyecto

```
APE_6/
├── modelo/                        # Logica de negocio (datos y estadistica)
│   ├── __init__.py
│   ├── generador_lcg.py           # LCG bueno y LCG malo
│   └── pruebas_estadisticas.py    # Chi-cuadrado y Kolmogorov-Smirnov
├── vista/                         # Presentacion (consola y graficas)
│   ├── __init__.py
│   ├── consola.py                 # Tablas en terminal
│   └── graficas.py                # Histogramas y CDF empirica vs teorica
├── controlador/                   # Orquestacion
│   ├── __init__.py
│   ├── validacion_controller.py   # Ejecuta la practica completa
│   └── benchmark_controller.py    # Mide Python y ejecuta Java
├── java/
│   └── ValidacionLCG.java         # Misma logica en Java + benchmark
├── resultados/                    # Se crea al ejecutar (CSV y PNG)
├── validacion_lcg.py              # Punto de entrada de la practica
├── benchmark_comparativo.py       # Punto de entrada del benchmark
├── requirements.txt
└── README.md
```

La arquitectura **Modelo - Vista - Controlador** se respeta asi:

- **Modelo:** `modelo/generador_lcg.py` y `modelo/pruebas_estadisticas.py`.
- **Vista:** `vista/consola.py` y `vista/graficas.py`.
- **Controlador:** `controlador/validacion_controller.py` y
  `controlador/benchmark_controller.py`.
- **Puntos de entrada:** `validacion_lcg.py` y `benchmark_comparativo.py`.

## 2. Requisitos

- Python 3.10 o superior.
- Java JDK 17 o superior (`javac` y `java` en el PATH).
- Dependencias de Python: `numpy`, `pandas`, `matplotlib`, `scipy`.

## 3. Instalacion de dependencias

### Linux / macOS

```bash
cd APE_6
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si ya existe un entorno virtual en la carpeta padre (`../.venv`), tambien puede
activarse y usarse:

```bash
source ../.venv/bin/activate
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
cd APE_6
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Instalacion individual (alternativa)

```bash
pip install numpy pandas matplotlib scipy
```

Verificacion rapida:

```bash
python -c "import numpy, pandas, matplotlib, scipy; print('OK')"
javac -version
java -version
```

## 4. Ejecucion

Todos los comandos se ejecutan **desde la carpeta `APE_6`**.

### 4.1 Validacion estadistica en Python

```bash
python validacion_lcg.py
```

Opciones disponibles:

```bash
python validacion_lcg.py --n 10000 --k 10 --alfa 0.05
```

Este comando:

1. Genera `N = 10,000` numeros con el LCG bueno y con el LCG malo.
2. Guarda las muestras en `resultados/lcg_bueno.csv` y
   `resultados/lcg_malo.csv`.
3. Ejecuta Chi-cuadrado (`k = 10`, `gl = 9`) y Kolmogorov-Smirnov.
4. Muestra las tablas de intervalos, `O_i`, `E_i`, `D+`, `D-`, `D`, `p` y la
   decision estadistica.
5. Genera las graficas:
   - `resultados/chi_lcg_bueno.png`
   - `resultados/chi_lcg_malo.png`
   - `resultados/ks_lcg_bueno.png`
   - `resultados/ks_lcg_malo.png`
   - `resultados/comparativa.png`
6. Guarda un resumen en `resultados/resumen_validacion.csv`.

### 4.2 Benchmark Python vs Java

```bash
python benchmark_comparativo.py
```

Opcionalmente se puede cambiar el numero de repeticiones:

```bash
python benchmark_comparativo.py --repeticiones 5
```

El script compila `java/ValidacionLCG.java` si es necesario, ejecuta el
benchmark de Java y mide lo mismo en Python para
`N = 1000, 10000, 100000, 1000000`. Genera la tabla con las columnas:

`N`, `Tiempo Python (ms)`, `Tiempo Java (ms)`, `Estadístico Chi2`,
`Estadístico KS`, `Decisión H0`.

La tabla se guarda en `resultados/benchmark_comparativo.csv`.

### 4.3 Java de forma independiente

```bash
javac java/ValidacionLCG.java
java -cp java ValidacionLCG
```

Salida esperada (formato CSV):

```
N;tiempo_ms;chi2;ks;decision
1000;...
10000;...
100000;...
1000000;...
```

Tambien se puede ejecutar un solo tamano:

```bash
java -cp java ValidacionLCG 10000
```

## 5. Pruebas implementadas

### Chi-cuadrado

- Se divide `[0,1]` en `k = 10` subintervalos de igual amplitud.
- `E_i = N / k`.
- `chi2 = sum((O_i - E_i)^2 / E_i)`.
- Grados de libertad: `gl = k - 1 = 9`.
- `p = P(Chi2_gl >= chi2)`.
- Decision: si `p >= 0.05`, **no se rechaza H0**; si `p < 0.05`, **se rechaza H0**.

### Kolmogorov-Smirnov

- Se ordena la muestra: `x_1 <= x_2 <= ... <= x_N`.
- `F_n(x_i) = i / N`.
- `F(x_i) = x_i` (uniforme `U(0,1)`).
- `D+ = max(i/N - x_i)`.
- `D- = max(x_i - (i-1)/N)`.
- `D = max(D+, D-) = sup |F_n(x) - F(x)|`.
- Se calcula el `p-valor` (exacto para muestras pequenas y asintotico de
  Kolmogorov con correccion de Stephens para muestras grandes).
- Misma regla de decision con `alfa = 0.05`.

## 6. Interpretacion de resultados

- **LCG bueno** (`a = 1664525`, `c = 1013904223`, `m = 2^32`,
  semilla `12345`): los valores se aproximan a `U(0,1)`, por lo que
  `p >= 0.05` y **no se rechaza H0**.
- **LCG malo** (`a = 5`, `c = 1`, `m = 16`): solo produce 16 valores distintos
  y un periodo muy corto. Chi-cuadrado da un estadistico muy grande y `p`
  practicamente `0`; Kolmogorov-Smirnov tambien detecta la desviacion.
  En ambos casos **se rechaza H0**.

## 7. Solucion de problemas

- **`ModuleNotFoundError`:** active el entorno virtual e instale
  `requirements.txt`.
- **`javac: command not found`:** instale un JDK (por ejemplo,
  `sudo apt install default-jdk` en Ubuntu/Debian).
- **Solo guardar graficas (sin ventana):** ejecute `python validacion_lcg.py --no-mostrar`. Por defecto tambien se muestran en una ventana.
- **Permisos en Windows:** si PowerShell bloquea la activacion del entorno,
  ejecute `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
