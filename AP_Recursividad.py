MAX_FACTORIAL = 500
MAX_FIBONACCI = 30


def factorial(n: int) -> int:
    """Calcula n! recursivamente para enteros entre 0 y MAX_FACTORIAL."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("El valor debe ser un número entero.")
    if not 0 <= n <= MAX_FACTORIAL:
        raise ValueError(f"El valor debe estar entre 0 y {MAX_FACTORIAL}.")
    if n == 0:
        return 1  # Caso base: 0! es 1 y detiene las llamadas recursivas.
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Devuelve el término n de Fibonacci, limitado para evitar llamadas excesivas."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("El valor debe ser un número entero.")
    if not 0 <= n <= MAX_FIBONACCI:
        raise ValueError(f"El valor debe estar entre 0 y {MAX_FIBONACCI}.")
    if n == 0:
        return 0  # Caso base: el primer término de la sucesión es 0.
    if n == 1:
        return 1  # Caso base: el segundo término de la sucesión es 1.
    return fibonacci(n - 1) + fibonacci(n - 2)


def mcd(a: int, b: int) -> int:
    """Calcula recursivamente el máximo común divisor de dos enteros."""
    if isinstance(a, bool) or not isinstance(a, int):
        raise ValueError("El primer valor debe ser un número entero.")
    if isinstance(b, bool) or not isinstance(b, int):
        raise ValueError("El segundo valor debe ser un número entero.")

    a, b = abs(a), abs(b)
    if b == 0:
        return a  # Caso base: si b es 0, el MCD es a.
    return mcd(b, a % b)


if __name__ == "__main__":
    print("Factoriales:")
    for numero in (0, 1, 5):
        print(f"{numero}! = {factorial(numero)}")

    print("\nSucesión de Fibonacci:")
    for indice in (0, 1, 7, 10):
        print(f"F({indice}) = {fibonacci(indice)}")

    print("\nMáximo común divisor:")
    for a, b in ((48, 18), (7, 1), (-24, 18), (0, 0)):
        print(f"MCD({a}, {b}) = {mcd(a, b)}")

    print("\nComprobación de valores fuera de rango y tipos no válidos:")
    for descripcion, accion in (
        ("factorial negativo", lambda: factorial(-1)),
        ("factorial demasiado grande", lambda: factorial(MAX_FACTORIAL + 1)),
        ("Fibonacci negativo", lambda: fibonacci(-1)),
        ("Fibonacci demasiado grande", lambda: fibonacci(MAX_FIBONACCI + 1)),
        ("entrada no entera", lambda: factorial(2.5)),
    ):
        try:
            accion()
        except ValueError as error:
            print(f"Validación correcta para {descripcion}: {error}")
        else:
            raise AssertionError(f"Se esperaba rechazar {descripcion}.")
