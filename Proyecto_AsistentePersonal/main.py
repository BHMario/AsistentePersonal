import funciones


def mostrar_menu_principal() -> None:
    """Imprime las opciones principales del asistente."""
    print("\n" + "=" * 32)
    print("    ASISTENTE PERSONAL")
    print("=" * 32)
    print("1. Gestión de compras")
    print("2. Gestión económica")
    print("3. Conversores")
    print("4. Agenda de contactos")
    print("5. Gestión de productos")
    print("6. Utilidades matemáticas")
    print("7. Análisis de información")
    print("8. Salir")


def gestionar_compras() -> None:
    """Pide los datos de una compra y muestra sus importes calculados."""
    print("\n--- Gestión de compras ---")
    precio = funciones.pedir_float("Precio unitario: ", minimo=0)
    cantidad = funciones.pedir_entero("Cantidad: ", minimo=0)
    descuento = funciones.pedir_float(
        "Descuento porcentual (0 si no se aplica): ", minimo=0, maximo=100
    )
    iva = funciones.pedir_float("Porcentaje de IVA: ", minimo=0)

    subtotal, ahorro, cuota_iva, total = funciones.calcular_compra(
        precio, cantidad, descuento, iva
    )
    print(f"Subtotal: {subtotal:.2f} €")
    print(f"Ahorro por descuento: {ahorro:.2f} €")
    print(f"IVA: {cuota_iva:.2f} €")
    print(f"Total: {total:.2f} €")


def gestionar_economia() -> None:
    """Ofrece el control de presupuesto y el reparto de una cuenta."""
    while True:
        print("\n--- Gestión económica ---")
        print("1. Revisar presupuesto y gastos")
        print("2. Repartir una cuenta")
        print("3. Volver al menú principal")
        opcion = funciones.pedir_entero("Elige una opción: ", minimo=1, maximo=3)

        if opcion == 1:
            presupuesto = funciones.pedir_float("Presupuesto disponible: ", minimo=0)
            numero_gastos = funciones.pedir_entero(
                "¿Cuántos gastos quieres introducir?: ", minimo=0
            )
            gastos = []
            for indice in range(numero_gastos):
                gasto = funciones.pedir_float(
                    f"Importe del gasto {indice + 1}: ", minimo=0
                )
                gastos.append(gasto)

            total, restante, dentro_presupuesto = funciones.evaluar_presupuesto(
                presupuesto, *gastos
            )
            print(f"Gastos acumulados: {total:.2f} €")
            print(f"Saldo del presupuesto: {restante:.2f} €")
            if dentro_presupuesto:
                print("Los gastos están dentro del presupuesto.")
            else:
                print("Se ha superado el presupuesto.")
        elif opcion == 2:
            total = funciones.pedir_float("Importe total de la cuenta: ", minimo=0)
            personas = funciones.pedir_entero(
                "Número de personas: ", minimo=1
            )
            cuota = funciones.repartir_gastos(total, personas)
            print(f"Cada persona debe aportar {cuota:.2f} €.")
        else:
            return


def gestionar_conversores() -> None:
    """Muestra un submenú para conversiones de temperatura, tiempo y distancia."""
    while True:
        print("\n--- Conversores ---")
        print("1. Celsius a Fahrenheit")
        print("2. Fahrenheit a Celsius")
        print("3. Minutos a horas")
        print("4. Minutos a segundos")
        print("5. Kilómetros a millas")
        print("6. Kilómetros a metros")
        print("7. Volver al menú principal")
        opcion = funciones.pedir_entero("Elige una conversión: ", minimo=1, maximo=7)

        if opcion == 1:
            valor = funciones.pedir_float("Temperatura en Celsius: ")
            resultado = funciones.celsius_a_fahrenheit(valor)
            print(f"{valor:g} °C equivalen a {resultado:.2f} °F.")
        elif opcion == 2:
            valor = funciones.pedir_float("Temperatura en Fahrenheit: ")
            resultado = funciones.fahrenheit_a_celsius(valor)
            print(f"{valor:g} °F equivalen a {resultado:.2f} °C.")
        elif opcion == 3:
            valor = funciones.pedir_float("Tiempo en minutos: ", minimo=0)
            resultado = funciones.minutos_a_horas(valor)
            print(f"{valor:g} minutos equivalen a {resultado:.2f} horas.")
        elif opcion == 4:
            valor = funciones.pedir_float("Tiempo en minutos: ", minimo=0)
            resultado = funciones.minutos_a_segundos(valor)
            print(f"{valor:g} minutos equivalen a {resultado:.2f} segundos.")
        elif opcion == 5:
            valor = funciones.pedir_float("Distancia en kilómetros: ", minimo=0)
            resultado = funciones.kilometros_a_millas(valor)
            print(f"{valor:g} km equivalen a {resultado:.2f} millas.")
        elif opcion == 6:
            valor = funciones.pedir_float("Distancia en kilómetros: ", minimo=0)
            resultado = funciones.kilometros_a_metros(valor)
            print(f"{valor:g} km equivalen a {resultado:.2f} metros.")
        else:
            return


def gestionar_agenda(
    contactos: list[funciones.Contacto],
) -> list[funciones.Contacto]:
    """Permite ordenar, buscar y añadir contactos durante la ejecución."""
    while True:
        print("\n--- Agenda de contactos ---")
        print("1. Mostrar contactos ordenados")
        print("2. Buscar contacto")
        print("3. Añadir contacto")
        print("4. Volver al menú principal")
        opcion = funciones.pedir_entero("Elige una opción: ", minimo=1, maximo=4)

        if opcion == 1:
            contactos_ordenados = funciones.ordenar_contactos(contactos)
            if contactos_ordenados:
                for contacto in contactos_ordenados:
                    print(f"{contacto['nombre']} - {contacto.get('telefono', 'Sin teléfono')}")
            else:
                print("La agenda está vacía.")
        elif opcion == 2:
            coincidencia = funciones.pedir_texto(
                "Introduce el nombre o parte del nombre: "
            )
            resultados = funciones.buscar_contactos(contactos, coincidencia)
            if resultados:
                for contacto in resultados:
                    print(f"{contacto['nombre']} - {contacto.get('telefono', 'Sin teléfono')}")
            else:
                print("No se encontraron contactos.")
        elif opcion == 3:
            nombre = funciones.pedir_texto("Nombre del contacto: ")
            if any(
                contacto["nombre"].casefold() == nombre.casefold()
                for contacto in contactos
            ):
                print("Ya existe un contacto con ese nombre.")
                continue
            telefono = funciones.pedir_texto("Teléfono: ")
            contactos = contactos + [{"nombre": nombre, "telefono": telefono}]
            print(f"Contacto añadido: {nombre}.")
        else:
            return contactos


def gestionar_productos(
    productos: list[funciones.Producto],
) -> list[funciones.Producto]:
    """Permite buscar, registrar y mantener las existencias del inventario."""
    while True:
        print("\n--- Gestión de productos ---")
        print("1. Mostrar inventario")
        print("2. Buscar producto")
        print("3. Registrar producto")
        print("4. Establecer existencias")
        print("5. Reponer existencias")
        print("6. Mostrar productos con stock bajo")
        print("7. Volver al menú principal")
        opcion = funciones.pedir_entero("Elige una opción: ", minimo=1, maximo=7)

        if opcion == 1:
            if productos:
                for producto in productos:
                    print(
                        f"{producto['nombre']} | Precio: {producto['precio']} € "
                        f"| Existencias: {producto['existencias']}"
                    )
            else:
                print("El inventario está vacío.")
        elif opcion == 2:
            coincidencia = funciones.pedir_texto(
                "Introduce el nombre o parte del nombre: "
            )
            resultados = funciones.buscar_productos(productos, coincidencia)
            if resultados:
                for producto in resultados:
                    print(producto)
            else:
                print("No se encontraron productos.")
        elif opcion == 3:
            nombre = funciones.pedir_texto("Nombre del producto: ")
            precio = funciones.pedir_float("Precio unitario: ", minimo=0)
            existencias = funciones.pedir_entero("Existencias iniciales: ", minimo=0)
            try:
                productos = funciones.registrar_producto(
                    productos, nombre, precio, existencias
                )
            except ValueError as error:
                print(f"No se pudo registrar el producto: {error}")
            else:
                print(f"Producto '{nombre}' registrado.")
        elif opcion == 4:
            nombre = funciones.pedir_texto("Producto que quieres actualizar: ")
            existencias = funciones.pedir_entero(
                "Nuevo número de existencias: ", minimo=0
            )
            try:
                productos = funciones.actualizar_stock(
                    productos, nombre, existencias
                )
            except ValueError as error:
                print(f"No se pudo actualizar el stock: {error}")
            else:
                print(f"Existencias actualizadas para '{nombre}'.")
        elif opcion == 5:
            nombre = funciones.pedir_texto("Producto que quieres reponer: ")
            cantidad = funciones.pedir_entero("Unidades que añadir: ", minimo=1)
            try:
                productos = funciones.reponer_stock(productos, nombre, cantidad)
            except ValueError as error:
                print(f"No se pudo reponer el stock: {error}")
            else:
                print(f"Se añadieron {cantidad} unidades a '{nombre}'.")
        elif opcion == 6:
            limite = funciones.pedir_entero(
                "Mostrar productos con existencias iguales o inferiores a: ",
                minimo=0,
            )
            productos_bajos = funciones.productos_stock_bajo(productos, limite)
            if productos_bajos:
                for producto in productos_bajos:
                    print(producto)
            else:
                print("No hay productos por debajo de ese límite.")
        else:
            return productos


def gestionar_matematicas() -> None:
    """Pide los valores necesarios y ejecuta una utilidad matemática."""
    while True:
        print("\n--- Utilidades matemáticas ---")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Máximo común divisor (MCD)")
        print("4. Volver al menú principal")
        opcion = funciones.pedir_entero("Elige una opción: ", minimo=1, maximo=4)

        if opcion == 1:
            numero = funciones.pedir_entero(
                f"Número para factorial (0-{funciones.MAX_FACTORIAL}): ",
                minimo=0,
                maximo=funciones.MAX_FACTORIAL,
            )
            print(f"{numero}! = {funciones.factorial(numero)}")
        elif opcion == 2:
            numero = funciones.pedir_entero(
                f"Índice de Fibonacci (0-{funciones.MAX_FIBONACCI}): ",
                minimo=0,
                maximo=funciones.MAX_FIBONACCI,
            )
            print(f"F({numero}) = {funciones.fibonacci(numero)}")
        elif opcion == 3:
            primero = funciones.pedir_entero("Primer número entero: ")
            segundo = funciones.pedir_entero("Segundo número entero: ")
            print(f"MCD({primero}, {segundo}) = {funciones.mcd(primero, segundo)}")
        else:
            return


def pedir_lista_numeros() -> list[float]:
    """Solicita una lista no vacía, preguntando cada valor por separado."""
    cantidad = funciones.pedir_entero(
        "¿Cuántos valores quieres introducir?: ", minimo=1
    )
    valores = []
    for indice in range(cantidad):
        valor = funciones.pedir_float(f"Valor {indice + 1}: ")
        valores.append(valor)
    return valores


def gestionar_analisis() -> None:
    """Calcula estadísticas o filtra valores de la lista introducida."""
    while True:
        print("\n--- Análisis de información ---")
        print("1. Calcular mínimo, máximo y media")
        print("2. Filtrar valores mayores que un límite")
        print("3. Volver al menú principal")
        opcion = funciones.pedir_entero("Elige una opción: ", minimo=1, maximo=3)

        if opcion == 1:
            valores = pedir_lista_numeros()
            minimo, maximo, media = funciones.estadisticas(valores)
            print(f"Mínimo: {minimo:g}")
            print(f"Máximo: {maximo:g}")
            print(f"Media: {media:.2f}")
        elif opcion == 2:
            valores = pedir_lista_numeros()
            limite = funciones.pedir_float("Límite mínimo: ")
            resultado = funciones.filtrar_mayores_que(valores, limite)
            print(f"Valores mayores que {limite:g}: {resultado}")
        else:
            return


def main() -> None:
    """Ejecuta el menú principal hasta que se elija la opción de salida."""
    contactos = [
        {"nombre": "Mario Sánchez", "telefono": "600111222"},
        {"nombre": "Juan Jiménez", "telefono": "600333444"},
        {"nombre": "Ronnald Benítez", "telefono": "600555666"},
    ]
    productos: list[funciones.Producto] = [
        {"nombre": "Cuaderno", "precio": 2.50, "existencias": 3},
        {"nombre": "Bolígrafo azul", "precio": 0.80, "existencias": 20},
        {"nombre": "Lápiz", "precio": 0.60, "existencias": 5},
    ]

    while True:
        mostrar_menu_principal()
        opcion = funciones.pedir_entero("Selecciona una opción: ", minimo=1, maximo=8)

        if opcion == 1:
            gestionar_compras()
        elif opcion == 2:
            gestionar_economia()
        elif opcion == 3:
            gestionar_conversores()
        elif opcion == 4:
            contactos = gestionar_agenda(contactos)
        elif opcion == 5:
            productos = gestionar_productos(productos)
        elif opcion == 6:
            gestionar_matematicas()
        elif opcion == 7:
            gestionar_analisis()
        else:
            print("Gracias por utilizar el Asistente Personal. Hasta pronto")
            return


if __name__ == "__main__":
    main()
