import math
from typing import TypeAlias


Contacto: TypeAlias = dict[str, str]
Producto: TypeAlias = dict[str, object]

MAX_FACTORIAL = 500
MAX_FIBONACCI = 30


def _validar_numero(valor: object, nombre: str) -> float:
    """Valida un número finito y lo devuelve como float."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nombre} debe ser un número.")
    try:
        numero = float(valor)
    except OverflowError as error:
        raise ValueError(f"{nombre} está fuera del rango permitido.") from error
    if not math.isfinite(numero):
        raise ValueError(f"{nombre} debe ser un número finito.")
    return numero


def _validar_entero(valor: object, nombre: str, minimo: int = 0) -> int:
    """Valida un entero distinto de bool y comprueba su límite inferior."""
    if isinstance(valor, bool) or not isinstance(valor, int):
        raise ValueError(f"{nombre} debe ser un número entero.")
    if valor < minimo:
        raise ValueError(f"{nombre} debe ser como mínimo {minimo}.")
    return valor


def _validar_texto(texto: object, nombre: str) -> str:
    """Devuelve texto sin espacios exteriores o rechaza valores vacíos."""
    if not isinstance(texto, str) or not texto.strip():
        raise ValueError(f"{nombre} no puede estar vacío.")
    return texto.strip()


def pedir_float(
    mensaje: str,
    minimo: float | None = None,
    maximo: float | None = None,
) -> float:
    """Solicita un decimal, acepta coma o punto y repite hasta validarlo."""
    if minimo is not None:
        minimo = _validar_numero(minimo, "El límite mínimo")
    if maximo is not None:
        maximo = _validar_numero(maximo, "El límite máximo")
    if minimo is not None and maximo is not None and minimo > maximo:
        raise ValueError("El límite mínimo no puede superar al máximo.")

    while True:
        entrada = input(mensaje).strip()
        try:
            valor = float(entrada.replace(",", "."))
        except ValueError:
            print("Introduce un número válido.")
            continue
        if not math.isfinite(valor):
            print("Introduce un número finito.")
            continue
        if minimo is not None and valor < minimo:
            print(f"El valor debe ser como mínimo {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"El valor debe ser como máximo {maximo}.")
            continue
        return valor


def pedir_entero(
    mensaje: str,
    minimo: int | None = None,
    maximo: int | None = None,
) -> int:
    """Solicita un entero dentro de los límites indicados y repite si es inválido."""
    if minimo is not None and (isinstance(minimo, bool) or not isinstance(minimo, int)):
        raise ValueError("El límite mínimo debe ser un número entero.")
    if maximo is not None and (isinstance(maximo, bool) or not isinstance(maximo, int)):
        raise ValueError("El límite máximo debe ser un número entero.")
    if minimo is not None and maximo is not None and minimo > maximo:
        raise ValueError("El límite mínimo no puede superar al máximo.")

    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada)
        except ValueError:
            print("Introduce un número entero válido.")
            continue
        if minimo is not None and valor < minimo:
            print(f"El valor debe ser como mínimo {minimo}.")
            continue
        if maximo is not None and valor > maximo:
            print(f"El valor debe ser como máximo {maximo}.")
            continue
        return valor


def pedir_texto(mensaje: str) -> str:
    """Solicita texto no vacío y vuelve a preguntar si solo hay espacios."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El texto no puede estar vacío.")


def calcular_compra(
    precio_unitario: float,
    cantidad: int,
    descuento: float = 0.0,
    iva: float = 21.0,
) -> tuple[float, float, float, float]:
    """Devuelve subtotal, ahorro, cuota de IVA y total de una compra.

    El descuento porcentual se aplica antes del IVA. Los importes se redondean
    a dos decimales y se devuelven en ese orden para poder desempaquetarlos.
    """
    precio_unitario = _validar_numero(precio_unitario, "El precio unitario")
    descuento = _validar_numero(descuento, "El descuento")
    iva = _validar_numero(iva, "El IVA")
    if precio_unitario < 0:
        raise ValueError("El precio unitario no puede ser negativo.")
    cantidad = _validar_entero(cantidad, "La cantidad")
    if not 0 <= descuento <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    if iva < 0:
        raise ValueError("El IVA no puede ser negativo.")

    subtotal = round(precio_unitario * cantidad, 2)
    ahorro = round(subtotal * descuento / 100, 2)
    base_imponible = subtotal - ahorro
    cuota_iva = round(base_imponible * iva / 100, 2)
    total = round(base_imponible + cuota_iva, 2)
    return subtotal, ahorro, cuota_iva, total


def sumar_gastos(*gastos: float) -> float:
    """Suma una cantidad variable de gastos no negativos."""
    importes = [_validar_numero(gasto, "Cada gasto") for gasto in gastos]
    if any(importe < 0 for importe in importes):
        raise ValueError("Los gastos no pueden ser negativos.")
    return round(sum(importes), 2)


def evaluar_presupuesto(
    presupuesto: float, *gastos: float
) -> tuple[float, float, bool]:
    """Devuelve gastos totales, saldo restante e indicador de presupuesto válido."""
    presupuesto = _validar_numero(presupuesto, "El presupuesto")
    if presupuesto < 0:
        raise ValueError("El presupuesto no puede ser negativo.")
    total_gastos = sumar_gastos(*gastos)
    restante = round(presupuesto - total_gastos, 2)
    return total_gastos, restante, total_gastos <= presupuesto


def repartir_gastos(total: float, personas: int) -> float:
    """Calcula el importe equitativo por persona y evita repartir entre cero."""
    total = _validar_numero(total, "El total")
    if total < 0:
        raise ValueError("El total no puede ser negativo.")
    personas = _validar_entero(personas, "El número de personas", minimo=1)
    return round(total / personas, 2)


def registrar_movimiento(**datos: object) -> dict[str, object]:
    """Valida y devuelve un movimiento con concepto, importe y detalles opcionales."""
    if "concepto" not in datos or "importe" not in datos:
        raise ValueError("El movimiento requiere concepto e importe.")
    concepto = _validar_texto(datos["concepto"], "El concepto")
    importe = _validar_numero(datos["importe"], "El importe")
    movimiento = dict(datos)
    movimiento["concepto"] = concepto
    movimiento["importe"] = round(importe, 2)
    return movimiento


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte una temperatura Celsius a Fahrenheit."""
    return _validar_numero(celsius, "La temperatura") * 9 / 5 + 32


def fahrenheit_a_celsius(fahrenheit: float) -> float:
    """Convierte una temperatura Fahrenheit a Celsius."""
    return (_validar_numero(fahrenheit, "La temperatura") - 32) * 5 / 9


def minutos_a_horas(minutos: float) -> float:
    """Convierte minutos no negativos a horas."""
    minutos = _validar_numero(minutos, "Los minutos")
    if minutos < 0:
        raise ValueError("Los minutos no pueden ser negativos.")
    return minutos / 60


def minutos_a_segundos(minutos: float) -> float:
    """Convierte minutos no negativos a segundos."""
    minutos = _validar_numero(minutos, "Los minutos")
    if minutos < 0:
        raise ValueError("Los minutos no pueden ser negativos.")
    return minutos * 60


def kilometros_a_millas(kilometros: float) -> float:
    """Convierte kilómetros no negativos a millas."""
    kilometros = _validar_numero(kilometros, "La distancia")
    if kilometros < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return kilometros * 0.621371


def kilometros_a_metros(kilometros: float) -> float:
    """Convierte kilómetros no negativos a metros."""
    kilometros = _validar_numero(kilometros, "La distancia")
    if kilometros < 0:
        raise ValueError("La distancia no puede ser negativa.")
    return kilometros * 1000


def buscar_contactos(
    contactos: list[Contacto], coincidencia: str
) -> list[Contacto]:
    """Devuelve contactos cuyo nombre contiene el texto, sin distinguir mayúsculas."""
    texto = _validar_texto(coincidencia, "El texto de búsqueda").casefold()
    resultados = []
    for contacto in contactos:
        nombre = _validar_texto(contacto.get("nombre"), "El nombre del contacto")
        if texto in nombre.casefold():
            resultados.append(contacto.copy())
    return resultados


def ordenar_contactos(contactos: list[Contacto]) -> list[Contacto]:
    """Devuelve una copia de los contactos ordenada alfabéticamente por nombre."""
    for contacto in contactos:
        _validar_texto(contacto.get("nombre"), "El nombre del contacto")
    return sorted(contactos, key=lambda contacto: contacto["nombre"].casefold())


def buscar_productos(
    productos: list[Producto], coincidencia: str
) -> list[Producto]:
    """Busca productos por coincidencia parcial en el nombre."""
    texto = _validar_texto(coincidencia, "El texto de búsqueda").casefold()
    resultados = []
    for producto in productos:
        nombre = _validar_texto(producto.get("nombre"), "El nombre del producto")
        if texto in nombre.casefold():
            resultados.append(producto.copy())
    return resultados


def registrar_producto(
    productos: list[Producto],
    nombre: str,
    precio: float,
    existencias: int = 0,
) -> list[Producto]:
    """Devuelve una lista nueva con un producto añadido, rechazando duplicados."""
    nombre = _validar_texto(nombre, "El nombre del producto")
    precio = _validar_numero(precio, "El precio")
    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")
    existencias = _validar_entero(existencias, "Las existencias")
    for producto in productos:
        nombre_existente = producto.get("nombre")
        if (
            isinstance(nombre_existente, str)
            and nombre_existente.casefold() == nombre.casefold()
        ):
            raise ValueError(f"El producto '{nombre}' ya está registrado.")

    productos_actualizados = [producto.copy() for producto in productos]
    productos_actualizados.append(
        {
            "nombre": nombre,
            "precio": round(precio, 2),
            "existencias": existencias,
        }
    )
    return productos_actualizados


def actualizar_stock(
    productos: list[Producto], nombre: str, nuevas_existencias: int
) -> list[Producto]:
    """Devuelve una copia de la lista con el stock absoluto del producto actualizado."""
    nombre = _validar_texto(nombre, "El nombre del producto").casefold()
    nuevas_existencias = _validar_entero(
        nuevas_existencias, "Las existencias"
    )
    productos_actualizados = [producto.copy() for producto in productos]
    for producto in productos_actualizados:
        nombre_producto = producto.get("nombre")
        if isinstance(nombre_producto, str) and nombre_producto.casefold() == nombre:
            producto["existencias"] = nuevas_existencias
            return productos_actualizados
    raise ValueError(f"No se encontró el producto '{nombre}'.")


def reponer_stock(
    productos: list[Producto], nombre: str, cantidad: int
) -> list[Producto]:
    """Añade unidades al stock actual de un producto y devuelve una lista nueva."""
    nombre_buscado = _validar_texto(nombre, "El nombre del producto").casefold()
    cantidad = _validar_entero(cantidad, "La cantidad", minimo=1)
    productos_actualizados = [producto.copy() for producto in productos]
    for producto in productos_actualizados:
        nombre_producto = producto.get("nombre")
        if isinstance(nombre_producto, str) and nombre_producto.casefold() == nombre_buscado:
            existencias = _validar_entero(
                producto.get("existencias"), "Las existencias"
            )
            producto["existencias"] = existencias + cantidad
            return productos_actualizados
    raise ValueError(f"No se encontró el producto '{nombre.strip()}'.")


def productos_stock_bajo(
    productos: list[Producto], limite: int = 5
) -> list[Producto]:
    """Devuelve copias de productos con stock igual o inferior al límite."""
    limite = _validar_entero(limite, "El límite de stock")
    productos_bajos = []
    for producto in productos:
        existencias = _validar_entero(
            producto.get("existencias"), "Las existencias"
        )
        if existencias <= limite:
            productos_bajos.append(producto.copy())
    return productos_bajos


def factorial(n: int) -> int:
    """Calcula recursivamente el factorial de un entero dentro del límite seguro."""
    n = _validar_entero(n, "El valor")
    if n > MAX_FACTORIAL:
        raise ValueError(f"El valor no puede superar {MAX_FACTORIAL}.")
    if n == 0:
        return 1  # Caso base: 0! vale 1 y termina las llamadas recursivas.
    return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """Calcula recursivamente el término Fibonacci hasta el máximo permitido."""
    n = _validar_entero(n, "El valor")
    if n > MAX_FIBONACCI:
        raise ValueError(f"El valor no puede superar {MAX_FIBONACCI}.")
    if n == 0:
        return 0  # Caso base: el primer término de Fibonacci es 0.
    if n == 1:
        return 1  # Caso base: el segundo término de Fibonacci es 1.
    return fibonacci(n - 1) + fibonacci(n - 2)


def mcd(a: int, b: int) -> int:
    """Calcula recursivamente el máximo común divisor de dos enteros."""
    if isinstance(a, bool) or not isinstance(a, int):
        raise ValueError("El primer valor debe ser un número entero.")
    if isinstance(b, bool) or not isinstance(b, int):
        raise ValueError("El segundo valor debe ser un número entero.")
    a, b = abs(a), abs(b)
    if b == 0:
        return a  # Caso base: cuando b es 0, el MCD es a.
    return mcd(b, a % b)


def estadisticas(valores: list[float]) -> tuple[float, float, float]:
    """Devuelve mínimo, máximo y media de una lista numérica no vacía."""
    if not valores:
        raise ValueError("No se pueden calcular estadísticas de una lista vacía.")
    numeros = [_validar_numero(valor, "Cada valor") for valor in valores]
    return min(numeros), max(numeros), sum(numeros) / len(numeros)


def filtrar_mayores_que(valores: list[float], minimo: float) -> list[float]:
    """Devuelve los valores de la lista estrictamente mayores que el mínimo."""
    minimo = _validar_numero(minimo, "El mínimo")
    numeros = [_validar_numero(valor, "Cada valor") for valor in valores]
    return list(filter(lambda valor: valor > minimo, numeros))
