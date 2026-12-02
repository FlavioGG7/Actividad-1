# Proyecto Utilidades

Proyecto en Python que agrupa funciones de fechas y texto en un módulo
(`utilidades.py`) y un programa principal (`main.py`) que las importa y las usa.

## Estructura

```
proyecto_utilidades/
│
├── utilidades.py   # Módulo con las funciones
├── main.py         # Programa principal
└── README.md       # Documentación del proyecto
```

## Requisitos

- Python 3.6 o superior
- No requiere librerías externas (solo la biblioteca estándar)

## Funciones de `utilidades.py`

### 1. Conversión de fechas

Las fechas se manejan como texto en formato `"YYYY-MM-DD"`.

**`fecha_semana_despues(fecha_str)`**: devuelve la fecha una semana después.

```python
fecha_semana_despues("2026-11-25")  # "2026-12-02"
```

**`fecha_mes_antes(fecha_str)`**: devuelve la fecha un mes antes. Si el día no
existe en el mes anterior, usa el último día de ese mes.

```python
fecha_mes_antes("2026-03-31")  # "2026-02-28"
```

Ambas lanzan `ValueError` si la fecha no es válida.

### 2. Comparación de cadenas

**`comparar_cadenas(cad1, cad2)`**: devuelve una tupla con tres booleanos:
misma longitud, son iguales e iguales ignorando mayúsculas.

```python
comparar_cadenas("Hola", "hola")  # (True, False, True)
```

### 3. Contar palabra

**`contar_palabra(texto, palabra)`**: cuenta cuántas veces aparece una palabra
completa en un texto, ignorando mayúsculas.

```python
contar_palabra("La casa es una casa grande", "casa")  # 2
```

### 4. Convertir nombre a mayúsculas

**`nombre_mayusculas(nombre)`**: convierte un nombre completo a mayúsculas.

```python
nombre_mayusculas("Juan Pérez López")  # "JUAN PÉREZ LÓPEZ"
```

## Programa principal (`main.py`)

El programa importa el módulo `utilidades`, solicita al usuario:

1. Una fecha
2. Dos cadenas
3. Un texto y una palabra a buscar en él
4. Un nombre completo

Luego llama a las funciones y muestra los resultados formateados. Se repite
hasta que el usuario escribe `salir` (en cualquier pregunta).

## Uso

Desde la carpeta del proyecto:

```bash
python main.py
```

Ejemplo de ejecución:

```
=== Programa de utilidades ===
Escribe "salir" en cualquier momento para terminar.

Fecha (YYYY-MM-DD): 2026-03-31
Primera cadena: Hola
Segunda cadena: hola
Texto: La casa es una casa grande
Palabra a buscar en el texto: casa
Nombre completo: Juan Pérez López

--- Resultados ---
Una semana después de 2026-03-31: 2026-04-07
Un mes antes de 2026-03-31: 2026-02-28
Comparando "Hola" y "hola":
  - Misma longitud: True
  - Iguales: False
  - Iguales ignorando mayúsculas: True
La palabra "casa" aparece 2 vez/veces en el texto.
Nombre en mayúsculas: JUAN PÉREZ LÓPEZ
```

## Manejo de errores

Si la fecha es inexistente o tiene otro formato, `main.py` muestra un mensaje
de error y continúa con el resto de las funciones en lugar de detenerse.
