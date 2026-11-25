import math


def ordenar_contactos(
    contactos: list[dict[str, str]]
) -> list[dict[str, str]]:
    """Devuelve los contactos ordenados alfabéticamente por nombre."""
    for contacto in contactos:
        if not isinstance(contacto.get("nombre"), str):
            raise ValueError("Cada contacto debe tener un nombre válido.")
    return sorted(contactos, key=lambda contacto: contacto["nombre"].casefold())


def filtrar_mayores_que(valores: list[float], minimo: float) -> list[float]:
    """Devuelve los números de la lista estrictamente mayores que el mínimo."""
    if isinstance(minimo, bool) or not isinstance(minimo, (int, float)):
        raise ValueError("El mínimo debe ser un número.")
    if not math.isfinite(minimo):
        raise ValueError("El mínimo debe ser un número finito.")
    for valor in valores:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("La lista solo puede contener números.")
        if not math.isfinite(valor):
            raise ValueError("La lista no puede contener valores no finitos.")
    return list(filter(lambda valor: valor > minimo, valores))


if __name__ == "__main__":
    contactos = [
        {"nombre": "Lucía", "telefono": "600111222"},
        {"nombre": "ana", "telefono": "600333444"},
        {"nombre": "Mario", "telefono": "600555666"},
    ]
    print("Contactos ordenados alfabéticamente:")
    print(ordenar_contactos(contactos))
    print(f"Lista vacía: {ordenar_contactos([])}")

    numeros = [-3, 0, 1.5, 4, 8]
    print("\nFiltrado de números mayores que 1:")
    print(filtrar_mayores_que(numeros, 1))
    print(f"Lista vacía: {filtrar_mayores_que([], 1)}")
    print(f"Sin coincidencias: {filtrar_mayores_que(numeros, 10)}")

    print("\nComprobación de entradas no válidas:")
    for descripcion, accion in (
        ("contacto sin nombre", lambda: ordenar_contactos([{"telefono": "600000000"}])),
        ("mínimo no numérico", lambda: filtrar_mayores_que(numeros, "uno")),
        ("valor no numérico", lambda: filtrar_mayores_que([1, "dos"], 0)),
    ):
        try:
            accion()
        except ValueError as error:
            print(f"Validación correcta para {descripcion}: {error}")
        else:
            raise AssertionError(f"Se esperaba rechazar {descripcion}.")
