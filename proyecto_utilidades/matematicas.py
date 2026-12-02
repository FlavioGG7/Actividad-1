import math


def area_circulo(radio: float) -> float:
    """Devuelve el área de un círculo dado su radio."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * (radio ** 2)


def perimetro_circulo(radio: float) -> float:
    """Devuelve el perímetro (circunferencia) de un círculo dado su radio."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio


def es_primo(n: int) -> bool:
    """Devuelve True si n es un número primo, False en caso contrario."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n debe ser un número entero.")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limite = math.isqrt(n)
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False
    return True


def factorial(n: int) -> int:
    """Devuelve el factorial de un entero no negativo n."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n debe ser un número entero.")
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")

    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def _leer_flotante(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje).strip().replace(",", "."))
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número válido.")


def _leer_entero(mensaje: str) -> int:
    while True:
        try:
            return int(input(mensaje).strip())
        except ValueError:
            print("Entrada inválida. Por favor ingresa un número entero.")


def menu_interactivo() -> None:
    """Solicita al usuario qué operación realizar y pide los datos necesarios."""
    while True:
        print("\n--- MENÚ MATEMÁTICAS ---")
        print("1. Calcular área de un círculo")
        print("2. Calcular perímetro de un círculo")
        print("3. Verificar si un número es primo")
        print("4. Calcular el factorial de un número")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ").strip()

        try:
            if opcion == "1":
                radio = _leer_flotante("Ingresa el radio del círculo: ")
                print(f"Área: {area_circulo(radio):.4f}")
            elif opcion == "2":
                radio = _leer_flotante("Ingresa el radio del círculo: ")
                print(f"Perímetro: {perimetro_circulo(radio):.4f}")
            elif opcion == "3":
                n = _leer_entero("Ingresa un número entero: ")
                if es_primo(n):
                    print(f"{n} es un número primo.")
                else:
                    print(f"{n} NO es un número primo.")
            elif opcion == "4":
                n = _leer_entero("Ingresa un número entero no negativo: ")
                print(f"Factorial de {n}: {factorial(n)}")
            elif opcion == "5":
                print("¡Hasta luego!")
                break
            else:
                print("Opción no válida. Intenta de nuevo.")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    menu_interactivo()