import random


def mostrar_bienvenida() -> str:
    """Devuelve el mensaje de bienvenida del asistente personal."""
    return "Bienvenido/a al Asistente Personal de Mario Sánchez"


def consejo_aleatorio() -> str:
    """Devuelve un consejo elegido al azar de una lista predefinida."""
    consejos = (
        "Organiza tus tareas antes de empezar.",
        "Revisa los gastos para mantener el presupuesto.",
        "Haz una pausa corta para mejorar la concentración.",
        "Comprueba los productos con poco stock.",
    )
    # La selección aleatoria permite obtener una variante diferente al ejecutar.
    return random.choice(consejos)


def mostrar_menu() -> str:
    """Devuelve el texto con las ocho opciones del menú principal."""
    return (
        "1. Compras\n"
        "2. Economía\n"
        "3. Conversores\n"
        "4. Agenda de contactos\n"
        "5. Gestión de productos\n"
        "6. Utilidades matemáticas\n"
        "7. Análisis de información\n"
        "8. Salir"
    )


def mostrar_encabezado() -> None:
    """Imprime el banner de bienvenida y el menú principal."""
    print("=" * 32)
    print(mostrar_bienvenida())
    print("=" * 32)
    print(mostrar_menu())


if __name__ == "__main__":
    print("Comprobacion 1: bienvenida")
    print(mostrar_bienvenida())

    print("\nComprobacion 2: consejo aleatorio")
    print(consejo_aleatorio())

    print("\nComprobacion 3: menú completo")
    print(mostrar_menu())

    print("\nComprobacion 4: presentación integrada")
    mostrar_encabezado()
