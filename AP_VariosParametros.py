import math


def _validar_numero_finito(valor: float, nombre: str) -> None:
    """Comprueba que un valor sea numérico y finito."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nombre} debe ser un número.")
    if not math.isfinite(valor):
        raise ValueError(f"{nombre} debe ser un número finito.")


def calcular_compra(
    precio_unitario: float,
    cantidad: int,
    descuento: float = 0.0,
    iva: float = 21.0,
) -> tuple[float, float, float, float]:
    """Calcula subtotal, ahorro, IVA y total de una compra.

    El descuento se aplica antes del IVA. Los importes se expresan con dos
    decimales y se devuelve una tupla en ese orden.
    """
    _validar_numero_finito(precio_unitario, "El precio unitario")
    _validar_numero_finito(descuento, "El descuento")
    _validar_numero_finito(iva, "El IVA")
    if precio_unitario < 0:
        raise ValueError("El precio unitario no puede ser negativo.")
    if isinstance(cantidad, bool) or not isinstance(cantidad, int):
        raise ValueError("La cantidad debe ser un número entero.")
    if cantidad < 0:
        raise ValueError("La cantidad no puede ser negativa.")
    if not 0 <= descuento <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    if iva < 0:
        raise ValueError("El IVA no puede ser negativo.")

    subtotal = round(float(precio_unitario) * cantidad, 2)
    ahorro = round(subtotal * float(descuento) / 100, 2)
    base_imponible = subtotal - ahorro
    cuota_iva = round(base_imponible * float(iva) / 100, 2)
    total = round(base_imponible + cuota_iva, 2)
    return subtotal, ahorro, cuota_iva, total


def sumar_gastos(*gastos: float) -> float:
    """Suma cualquier cantidad de gastos no negativos."""
    for gasto in gastos:
        _validar_numero_finito(gasto, "Cada gasto")
        if gasto < 0:
            raise ValueError("Los gastos no pueden ser negativos.")
    return round(sum(gastos), 2)


def registrar_movimiento(**datos: object) -> dict[str, object]:
    """Devuelve un movimiento validado junto con sus detalles adicionales.

    Se requieren los campos ``concepto`` e ``importe``. El importe puede ser
    negativo para representar, por ejemplo, una devolución o un egreso.
    """
    if "concepto" not in datos or "importe" not in datos:
        raise ValueError("El movimiento requiere concepto e importe.")

    concepto = datos["concepto"]
    importe = datos["importe"]
    if not isinstance(concepto, str) or not concepto.strip():
        raise ValueError("El concepto debe ser un texto no vacío.")
    _validar_numero_finito(importe, "El importe")

    movimiento = dict(datos)
    movimiento["concepto"] = concepto.strip()
    movimiento["importe"] = round(float(importe), 2)
    return movimiento


if __name__ == "__main__":
    print("Cálculos de compra:")
    subtotal, ahorro, cuota_iva, total = calcular_compra(10, 3)
    print(
        f"Valores predeterminados: subtotal={subtotal:.2f}, "
        f"ahorro={ahorro:.2f}, IVA={cuota_iva:.2f}, total={total:.2f}"
    )

    subtotal, ahorro, cuota_iva, total = calcular_compra(
        25.50, 2, descuento=10, iva=10
    )
    print(
        f"Con descuento e IVA personalizados: subtotal={subtotal:.2f}, "
        f"ahorro={ahorro:.2f}, IVA={cuota_iva:.2f}, total={total:.2f}"
    )

    print("\nSuma de gastos:")
    print(f"Sin gastos: {sumar_gastos():.2f}")
    print(f"Con varios gastos: {sumar_gastos(12.50, 7, 0):.2f}")

    print("\nRegistro con detalles variables:")
    movimiento = registrar_movimiento(
        concepto="Compra de material",
        importe=18.75,
        categoria="Papelería",
        metodo_pago="tarjeta",
    )
    print(movimiento)

    print("\nComprobación de casos límite y entradas no válidas:")
    print(f"Compra de cero unidades: {calcular_compra(5, 0)}")
    for descripcion, precio, cantidad, descuento, iva in (
        ("precio negativo", -1, 1, 0, 21),
        ("cantidad negativa", 1, -1, 0, 21),
        ("descuento fuera de rango", 1, 1, 101, 21),
        ("IVA negativo", 1, 1, 0, -1),
    ):
        try:
            calcular_compra(precio, cantidad, descuento, iva)
        except ValueError as error:
            print(f"Validación correcta para {descripcion}: {error}")
        else:
            raise AssertionError(f"Se esperaba rechazar {descripcion}.")

    try:
        sumar_gastos(5, -1)
    except ValueError as error:
        print(f"Validación correcta para gastos negativos: {error}")
    else:
        raise AssertionError("Se esperaba rechazar un gasto negativo.")

    try:
        registrar_movimiento(concepto="Movimiento sin importe")
    except ValueError as error:
        print(f"Validación correcta para movimiento incompleto: {error}")
    else:
        raise AssertionError("Se esperaba rechazar un movimiento incompleto.")
