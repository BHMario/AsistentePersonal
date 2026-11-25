import math


def _validar_numero_finito(valor: float, nombre: str) -> None:
    """Rechaza valores que no sean números finitos."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nombre} debe ser un número.")
    if not math.isfinite(valor):
        raise ValueError(f"{nombre} debe ser un número finito.")


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte una temperatura Celsius a Fahrenheit."""
    _validar_numero_finito(celsius, "La temperatura")
    return celsius * 9 / 5 + 32


def horas_a_minutos(horas: float) -> float:
    """Convierte una cantidad no negativa de horas a minutos."""
    _validar_numero_finito(horas, "Las horas")
    if horas < 0:
        raise ValueError("Las horas no pueden ser negativas.")
    return horas * 60


def kilometros_a_millas(kilometros: float) -> float:
    """Convierte una distancia no negativa de kilómetros a millas."""
    _validar_numero_finito(kilometros, "La distancia")
    if kilometros < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return kilometros * 0.621371


if __name__ == "__main__":
    print("Conversión de Celsius a Fahrenheit:")
    for temperatura in (0, 25, -40):
        print(f"{temperatura} °C = {celsius_a_fahrenheit(temperatura)} °F")

    print("\nConversión de horas a minutos:")
    for horas in (0, 1, 1.5):
        print(f"{horas} h = {horas_a_minutos(horas)} min")

    print("\nConversión de kilómetros a millas:")
    for kilometros in (0, 1, 5):
        print(f"{kilometros} km = {kilometros_a_millas(kilometros):.3f} mi")

    print("\nComprobación de distancias y tiempos negativos:")
    try:
        horas_a_minutos(-1)
    except ValueError as error:
        print(f"Validación correcta para horas negativas: {error}")
    else:
        raise AssertionError("Se esperaba rechazar horas negativas.")

    try:
        kilometros_a_millas(-1)
    except ValueError as error:
        print(f"Validación correcta para kilómetros negativos: {error}")
    else:
        raise AssertionError("Se esperaba rechazar kilómetros negativos.")
