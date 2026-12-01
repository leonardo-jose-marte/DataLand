# PSeInt → Python

Aplicación de escritorio educativa para Python 3.10 o posterior, con Tkinter. No requiere paquetes de pip.

## Iniciar

Guarda `pseint_python.py` y ejecútalo en una terminal:

```bash
python3 pseint_python.py
```

En Windows también puedes usar `py pseint_python.py`. Si Python informa que falta `tkinter`, instala una distribución de Python que incluya Tcl/Tk.

## Uso

1. Escribe el pseudocódigo en el panel izquierdo o elige uno de los cinco ejemplos.
2. El panel derecho muestra automáticamente el Python equivalente. Los errores indican la línea.
3. Para `Leer`, coloca los datos en el cuadro Entradas, un valor por línea, en orden de lectura.
4. Pulsa Ejecutar. Los resultados aparecen en la consola inferior.
5. Puedes abrir y guardar archivos `.psc`, y exportar el resultado como `.py`.

## Sintaxis admitida

- `Proceso / FinProceso` o `Algoritmo / FinAlgoritmo` (el encabezado es opcional).
- `Definir x Como Entero`, `Real`, `Logico`, `Caracter` o `Cadena`.
- Asignación con `<-` o `:=`.
- Operaciones `+`, `-`, `*`, `/`, `^`, `MOD` y paréntesis.
- Comparaciones `=`, `<>`, `<`, `>`, `<=`, `>=`; operadores `Y`, `O`, `NO`.
- `Escribir` con argumentos separados por comas y `Leer` con variables previamente definidas.
- `Si … Entonces / SiNo / FinSi`.
- `Para i <- 1 Hasta 10 [Con Paso 2] Hacer / FinPara`.
- `Mientras … Hacer / FinMientras`.
- `Repetir / Hasta Que …`.
- Bloques anidados, comentarios `//` y punto y coma al final de línea.
- Funciones `abs`, `rc`, `trunc`, `redon` (nombres en minúsculas).

## Alcance

Es un traductor e intérprete educativo de un subconjunto de PSeInt, no el compilador oficial. Las palabras clave no distinguen mayúsculas; los nombres de variables sí. No admite arreglos, subprocesos, Segun ni todas las variantes de los perfiles de PSeInt. Usa nombres de variables sin tildes.

El bucle Para admite enteros e incluye el límite final. Las entradas lógicas son `Verdadero` o `Falso`. El código exportado usa la semántica de Python (por ejemplo, `redon` usa `round` y los booleanos se muestran como `True`/`False`). La aplicación no comprueba exhaustivamente los tipos después de las asignaciones; algunos errores se detectan al ejecutar.

La ejecución ocurre en otro proceso, con un límite de cinco segundos y 50 000 caracteres de salida. Es una herramienta local de aprendizaje, no un entorno aislado para ejecutar código no confiable ni un servicio público.

## Validación

Se probaron fórmulas, ambas ramas de Si/SiNo, los tres tipos de bucles, pasos negativos, bloques anidados, lectura lógica, preservación de cadenas y rechazo de sintaxis no admitida. Tkinter está disponible en el entorno de desarrollo. La interfaz gráfica no se verificó visualmente.
