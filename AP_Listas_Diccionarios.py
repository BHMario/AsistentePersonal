import math


def _validar_numero_finito(valor: float, nombre: str) -> None:
    """Comprueba que un valor sea numérico y finito."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nombre} debe ser un número.")
    if not math.isfinite(valor):
        raise ValueError(f"{nombre} debe ser un número finito.")


def buscar_contactos(
    contactos: list[dict[str, str]], coincidencia: str
) -> list[dict[str, str]]:
    """Busca contactos cuyo nombre contenga el texto indicado.

    La búsqueda no distingue mayúsculas de minúsculas y devuelve una lista
    vacía si no encuentra coincidencias.
    """
    if not isinstance(coincidencia, str):
        raise ValueError("El texto de búsqueda debe ser una cadena.")
    texto = coincidencia.strip().casefold()
    if not texto:
        raise ValueError("El texto de búsqueda no puede estar vacío.")

    resultados = []
    for contacto in contactos:
        nombre = contacto.get("nombre")
        if not isinstance(nombre, str):
            raise ValueError("Cada contacto debe tener un nombre válido.")
        if texto in nombre.casefold():
            resultados.append(contacto.copy())
    return resultados


def registrar_producto(
    productos: list[dict[str, object]],
    nombre: str,
    precio: float,
    existencias: int = 0,
) -> list[dict[str, object]]:
    """Devuelve una lista nueva con el producto añadido."""
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre del producto no puede estar vacío.")
    _validar_numero_finito(precio, "El precio")
    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")
    if isinstance(existencias, bool) or not isinstance(existencias, int):
        raise ValueError("Las existencias deben ser un número entero.")
    if existencias < 0:
        raise ValueError("Las existencias no pueden ser negativas.")

    nombre_limpio = nombre.strip()
    if any(
        isinstance(producto.get("nombre"), str)
        and producto["nombre"].casefold() == nombre_limpio.casefold()
        for producto in productos
    ):
        raise ValueError(f"El producto '{nombre_limpio}' ya está registrado.")

    productos_actualizados = [producto.copy() for producto in productos]
    productos_actualizados.append(
        {
            "nombre": nombre_limpio,
            "precio": round(float(precio), 2),
            "existencias": existencias,
        }
    )
    return productos_actualizados


def actualizar_stock(
    productos: list[dict[str, object]], nombre: str, nuevas_existencias: int
) -> list[dict[str, object]]:
    """Devuelve una lista nueva con las existencias del producto actualizadas."""
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre del producto no puede estar vacío.")
    if (
        isinstance(nuevas_existencias, bool)
        or not isinstance(nuevas_existencias, int)
        or nuevas_existencias < 0
    ):
        raise ValueError("Las existencias deben ser un entero no negativo.")

    nombre_buscado = nombre.strip().casefold()
    productos_actualizados = [producto.copy() for producto in productos]
    for producto in productos_actualizados:
        nombre_producto = producto.get("nombre")
        if isinstance(nombre_producto, str) and nombre_producto.casefold() == nombre_buscado:
            producto["existencias"] = nuevas_existencias
            return productos_actualizados
    raise ValueError(f"No se encontró el producto '{nombre.strip()}'.")


def buscar_productos(
    productos: list[dict[str, object]], coincidencia: str
) -> list[dict[str, object]]:
    """Busca productos por coincidencia parcial, sin distinguir mayúsculas."""
    if not isinstance(coincidencia, str):
        raise ValueError("El texto de búsqueda debe ser una cadena.")
    texto = coincidencia.strip().casefold()
    if not texto:
        raise ValueError("El texto de búsqueda no puede estar vacío.")

    resultados = []
    for producto in productos:
        nombre = producto.get("nombre")
        if not isinstance(nombre, str):
            raise ValueError("Cada producto debe tener un nombre válido.")
        if texto in nombre.casefold():
            resultados.append(producto.copy())
    return resultados


def productos_stock_bajo(
    productos: list[dict[str, object]], limite: int = 5
) -> list[dict[str, object]]:
    """Devuelve copias de productos con existencias iguales o inferiores al límite."""
    if isinstance(limite, bool) or not isinstance(limite, int) or limite < 0:
        raise ValueError("El límite de stock debe ser un entero no negativo.")

    productos_bajos = []
    for producto in productos:
        existencias = producto.get("existencias")
        if isinstance(existencias, bool) or not isinstance(existencias, int):
            raise ValueError("Cada producto debe tener existencias enteras.")
        if existencias < 0:
            raise ValueError("Las existencias no pueden ser negativas.")
        if existencias <= limite:
            productos_bajos.append(producto.copy())
    return productos_bajos


if __name__ == "__main__":
    contactos = [
        {"nombre": "Ana García", "telefono": "600111222"},
        {"nombre": "Mario Sánchez", "telefono": "600333444"},
        {"nombre": "María López", "telefono": "600555666"},
    ]
    print("Búsqueda parcial de contactos:")
    print(buscar_contactos(contactos, "mar"))
    print(f"Sin coincidencias: {buscar_contactos(contactos, 'inexistente')}")

    productos = [
        {"nombre": "Cuaderno", "precio": 2.50, "existencias": 3},
        {"nombre": "Bolígrafo azul", "precio": 0.80, "existencias": 20},
    ]
    productos = registrar_producto(productos, "Lápiz", 0.60, existencias=5)
    productos = actualizar_stock(productos, "lápiz", 12)
    print("\nProductos registrados y stock actualizado:")
    print(productos)
    print(f"Búsqueda parcial: {buscar_productos(productos, 'bolígrafo')}")
    print(f"Stock bajo (máximo 5): {productos_stock_bajo(productos, 5)}")
    print(f"Lista original intacta: {productos[0]}")

    print("\nComprobación de casos límite y entradas no válidas:")
    print(f"Lista vacía: {productos_stock_bajo([], 0)}")
    for descripcion, accion in (
        ("búsqueda vacía", lambda: buscar_contactos(contactos, " ")),
        ("precio negativo", lambda: registrar_producto(productos, "Pegamento", -1)),
        ("existencias negativas", lambda: registrar_producto(productos, "Tijeras", 1, -1)),
        ("producto duplicado", lambda: registrar_producto(productos, "lÁPIZ", 1)),
        ("producto inexistente", lambda: actualizar_stock(productos, "Regla", 1)),
    ):
        try:
            accion()
        except ValueError as error:
            print(f"Validación correcta para {descripcion}: {error}")
        else:
            raise AssertionError(f"Se esperaba rechazar {descripcion}.")
