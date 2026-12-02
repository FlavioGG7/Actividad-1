import re


def puede_votar(edad: int) -> bool:
    """Devuelve True si la edad es mayor o igual a 18, False en caso contrario."""
    if not isinstance(edad, int) or isinstance(edad, bool):
        raise TypeError("La edad debe ser un número entero.")
    if edad < 0:
        raise ValueError("La edad no puede ser negativa.")
    return edad >= 18


def es_palindromo(texto: str) -> bool:
    """Devuelve True si el texto es un palíndromo (ignorando espacios y mayúsculas)."""
    if not isinstance(texto, str):
        raise TypeError("El texto debe ser una cadena de caracteres.")
    texto_limpio = "".join(texto.split()).lower()
    return texto_limpio == texto_limpio[::-1]


def es_email_valido(email: str) -> bool:
    """Devuelve True si el email tiene un formato básico válido."""
    if not isinstance(email, str):
        return False
    patron = r"^[^\s@]+@[^\s@]+\.[^\s@]{2,}$"
    return bool(re.match(patron, email.strip()))


def _leer_entero(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número entero.")


def menu_interactivo() -> None:
    """Solicita al usuario qué validación realizar y pide los datos por consola."""
    while True:
        print("\n--- MENÚ VALIDACIONES ---")
        print("1. Verificar si puede votar")
        print("2. Verificar si un texto es palíndromo")
        print("3. Verificar si un email tiene formato válido")
        print("4. Salir")

        opcion = input("Elige una opción (1-4): ").strip()

        try:
            if opcion == "1":
                edad = _leer_entero("Ingresa la edad: ")
                if puede_votar(edad):
                    print("Sí puede votar.")
                else:
                    print("No puede votar.")
            elif opcion == "2":
                texto = input("Ingresa un texto o frase: ")
                if es_palindromo(texto):
                    print("Es un palíndromo.")
                else:
                    print("No es un palíndromo.")
            elif opcion == "3":
                email = input("Ingresa un correo electrónico: ")
                if es_email_valido(email):
                    print("El correo tiene un formato válido.")
                else:
                    print("El correo NO tiene un formato válido.")
            elif opcion == "4":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida. Intenta de nuevo.")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    menu_interactivo()