# APE 005 - Generador Congruencial Lineal (LCG)

Implementación del Generador Congruencial Lineal en Python y Java con
arquitectura Modelo-Vista-Controlador (MVC), exportación CSV, análisis de
período, prueba de uniformidad y comparación exacta entre ambos lenguajes.

## Fórmulas y parámetros

```text
X(n+1) = (a * X(n) + c) mod m
U(n)   = X(n) / m

a = 1664525
c = 1013904223
m = 2^32 = 4294967296
X(0) = 12345
Cantidad = 10000 valores
```

La observación `n = 0` es la semilla `X(0)`. Por tanto, para generar 10,000
valores se aplica la recurrencia 9,999 veces después de la semilla.

## Estructura del proyecto

```text
APE_5/
├── lcg_python.py                 # Punto de entrada Python
├── comparador.py                 # Compara los CSV de Python y Java
├── requirements.txt
├── model/                        # MODELO Python
│   ├── __init__.py
│   ├── generador_lcg.py          # Recurrencia y normalización
│   ├── registro_lcg.py           # Observación (n, X, U)
│   └── analisis_lcg.py           # Hull-Dobell, período, estadísticas
├── view/                         # VISTA Python
│   ├── __init__.py
│   └── vista_lcg.py              # Consola y gráficas matplotlib
├── controller/                   # CONTROLADOR Python
│   ├── __init__.py
│   └── controlador_lcg.py        # Orquesta modelo, vista y CSV
└── java_src/                     # Implementación Java
    ├── LCGJava.java              # Punto de entrada Java
    ├── model/
    │   ├── GeneradorLCG.java
    │   ├── RegistroLCG.java
    │   ├── AnalizadorLCG.java
    │   ├── ResultadoHullDobell.java
    │   └── ResumenEstadistico.java
    ├── controller/
    │   └── ControladorLCG.java
    └── view/
        └── VistaLCG.java
```

Archivos generados al ejecutar:

| Archivo | Origen |
|---|---|
| `resultados_python.csv` | Python, semilla 12345 |
| `resultados_python_semilla_67890.csv` | Python, segunda corrida |
| `resultados_java.csv` | Java, semilla 12345 |
| `resultados_java_semilla_<n>.csv` | Java con otra semilla |
| `graficas/*.png` | Gráficas de secuencia y comparación |

## Requisitos

- Python 3.10 o superior con `matplotlib`.
- JDK 17 o superior (`javac` y `java`).

Instalación de la dependencia de Python:

```bash
cd /home/richard/Documentos/APEs.py/APE_5
python3 -m pip install -r requirements.txt
```

Si se usa el entorno virtual del repositorio, activarlo antes:

```bash
source ../.venv/bin/activate
```

## Ejecución desde la terminal integrada de VS Code

Abrir la carpeta `APE_5` en VS Code y abrir la terminal integrada con
`Ctrl + ñ` (o `Ver > Terminal`). Verificar que el directorio actual sea
`APE_5`; si no, ejecutar:

```bash
cd /home/richard/Documentos/APEs.py/APE_5
```

### 1. Python

```bash
python3 lcg_python.py
```

Genera `resultados_python.csv`, ejecuta la segunda corrida con semilla 67890,
muestra estadísticas, abre las gráficas y guarda los PNG en `graficas/`.

Opciones útiles:

```bash
# Solo la semilla base, sin segunda corrida
python3 lcg_python.py --solo-base

# Sin ventanas de matplotlib (solo guarda los PNG)
python3 lcg_python.py --sin-graficas

# Cambiar semilla y cantidad
python3 lcg_python.py --semilla 67890 --n 10000 --solo-base
```

### 2. Java

Compilar desde `APE_5`:

```bash
javac -d build java_src/LCGJava.java java_src/model/*.java \
  java_src/controller/*.java java_src/view/*.java
```

Ejecutar la corrida oficial:

```bash
java -cp build LCGJava
```

Genera `resultados_java.csv` con semilla 12345 y 10,000 valores.

Otras ejecuciones:

```bash
# Semilla distinta -> resultados_java_semilla_67890.csv
java -cp build LCGJava 67890

# Semilla y cantidad personalizadas
java -cp build LCGJava 12345 10000
```

La consola de Java puede mostrar la coma decimal según la configuración
regional del sistema; el archivo CSV siempre usa punto decimal.

### 3. Comparador

Con ambos CSV generados:

```bash
python3 comparador.py
```

Muestra las primeras 20 observaciones con `n`, `X_Python`, `U_Python`,
`X_Java`, `U_Java` y la diferencia `U_Python - U_Java`. Al final indica si las
secuencias son idénticas. El script termina con código 1 si encuentra
diferencias.

También se pueden indicar rutas explícitas:

```bash
python3 comparador.py --python resultados_python.csv --java resultados_java.csv
```

## Análisis incluido

- **Período observado:** detecta si un `X(n)` se repite dentro de los valores
  generados.
- **Teorema de Hull-Dobell:** verifica las tres condiciones de período completo.
  Con estos parámetros se cumple `período completo = True`:
  `mcd(c, m) = 1`, `(a - 1)` es divisible por los factores primos de `m` y,
  como `m` es múltiplo de 4, `(a - 1)` también es divisible por 4.
- **Estadísticas:** media, varianza, desviación, mínimo y máximo de `U(n)`.
- **Chi-cuadrado:** prueba de bondad de ajuste a `Uniforme(0, 1)` con 10 bins y
  `α = 0.05`.
- **Comparación de semillas:** diferencia de medias, máxima diferencia,
  estadístico KS y correlación de Pearson.
- **Gráficas:** dispersión `U(n)` vs `n`, histograma con la densidad uniforme y
  comparación de las dos semillas.

## Nota sobre Java y el desbordamiento

`m = 2^32` no cabe en un `int` con signo. Por eso Java usa `long` para `X(n)`,
`a`, `c` y `m`. El producto `a * X(n)` alcanza aproximadamente `7.1e15`, muy por
debajo de `Long.MAX_VALUE` (`9.22e18`), de modo que la operación y el módulo son
exactos y coinciden con Python, que usa enteros de precisión arbitraria.
