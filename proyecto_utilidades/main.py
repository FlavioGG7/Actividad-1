"""Programa principal: usa las funciones del módulo utilidades.

Se repite hasta que el usuario escriba "salir".
"""

import utilidades


class Salir(Exception):
    """Se lanza cuando el usuario escribe 'salir'."""


def leer(mensaje):
    """Pide un dato al usuario; si escribe 'salir', termina el programa."""
    dato = input(mensaje).strip()
    if dato.lower() == "salir":
        raise Salir
    return dato


def main():
    print("=== Programa de utilidades ===")
    print('Escribe "salir" en cualquier momento para terminar.\n')

    while True:
        try:
            fecha = leer("Fecha (YYYY-MM-DD): ")
            cad1 = leer("Primera cadena: ")
            cad2 = leer("Segunda cadena: ")
            texto = leer("Texto: ")
            palabra = leer("Palabra a buscar en el texto: ")
            nombre = leer("Nombre completo: ")
        except Salir:
            print("¡Hasta luego!")
            break

        print("\n--- Resultados ---")

        # 1. Fechas
        try:
            print(f"Una semana después de {fecha}: "
                  f"{utilidades.fecha_semana_despues(fecha)}")
            print(f"Un mes antes de {fecha}: "
                  f"{utilidades.fecha_mes_antes(fecha)}")
        except ValueError:
            print("Fecha inválida. Usa el formato YYYY-MM-DD.")

        # 2. Comparación de cadenas
        misma_long, iguales, iguales_ci = utilidades.comparar_cadenas(cad1, cad2)
        print(f'Comparando "{cad1}" y "{cad2}":')
        print(f"  - Misma longitud: {misma_long}")
        print(f"  - Iguales: {iguales}")
        print(f"  - Iguales ignorando mayúsculas: {iguales_ci}")

        # 3. Contar palabra
        veces = utilidades.contar_palabra(texto, palabra)
        print(f'La palabra "{palabra}" aparece {veces} vez/veces en el texto.')

        # 4. Nombre en mayúsculas
        print(f"Nombre en mayúsculas: {utilidades.nombre_mayusculas(nombre)}")
        print()


if __name__ == "__main__":
    main()
