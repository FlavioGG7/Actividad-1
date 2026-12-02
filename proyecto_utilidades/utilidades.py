"""Módulo de utilidades: funciones de fechas, texto y validaciones.

Las fechas se manejan como texto en formato "YYYY-MM-DD".
"""

import calendar
import re
from datetime import datetime, timedelta

FORMATO = "%Y-%m-%d"


# ---------------------------------------------------------------
# 1. Conversión de fechas
# ---------------------------------------------------------------
def fecha_semana_despues(fecha_str):
    """Devuelve la fecha correspondiente a una semana después.

    Args:
        fecha_str (str): Fecha en formato "YYYY-MM-DD".

    Returns:
        str: Fecha una semana después, en formato "YYYY-MM-DD".

    Raises:
        ValueError: Si la fecha no es válida o no tiene el formato esperado.
    """
    fecha = datetime.strptime(fecha_str, FORMATO)
    return (fecha + timedelta(weeks=1)).strftime(FORMATO)


def fecha_mes_antes(fecha_str):
    """Devuelve la fecha correspondiente a un mes antes.

    Si el día no existe en el mes anterior (por ejemplo, 31 de marzo),
    se usa el último día de ese mes.

    Args:
        fecha_str (str): Fecha en formato "YYYY-MM-DD".

    Returns:
        str: Fecha un mes antes, en formato "YYYY-MM-DD".

    Raises:
        ValueError: Si la fecha no es válida o no tiene el formato esperado.
    """
    fecha = datetime.strptime(fecha_str, FORMATO)

    mes = fecha.month - 1 or 12
    anio = fecha.year - 1 if fecha.month == 1 else fecha.year

    ultimo_dia = calendar.monthrange(anio, mes)[1]
    dia = min(fecha.day, ultimo_dia)

    return datetime(anio, mes, dia).strftime(FORMATO)


# ---------------------------------------------------------------
# 2. Comparación de cadenas
# ---------------------------------------------------------------
def comparar_cadenas(cad1, cad2):
    """Compara dos cadenas.

    Returns:
        tuple: (misma_longitud, son_iguales, iguales_ignorando_mayusculas),
        los tres valores son booleanos.
    """
    misma_longitud = len(cad1) == len(cad2)
    son_iguales = cad1 == cad2
    iguales_sin_mayusculas = cad1.lower() == cad2.lower()
    return misma_longitud, son_iguales, iguales_sin_mayusculas


# ---------------------------------------------------------------
# 3. Contar palabra
# ---------------------------------------------------------------
def contar_palabra(texto, palabra):
    """Cuenta cuántas veces aparece una palabra en un texto.

    Ignora mayúsculas y minúsculas, y cuenta solo palabras completas
    (la palabra "casa" no se cuenta dentro de "casamiento").
    """
    palabras = re.findall(r"\w+", texto.lower())
    return palabras.count(palabra.lower())


# ---------------------------------------------------------------
# 4. Convertir nombre a mayúsculas
# ---------------------------------------------------------------
def nombre_mayusculas(nombre):
    """Convierte un nombre completo a mayúsculas."""
    return nombre.upper()
