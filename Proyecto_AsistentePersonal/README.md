# Aplicación Asistente Personal

Aplicación de consola que organiza las operaciones del proyecto en un menú
repetible. El archivo `main.py` gestiona las preguntas, los menús y la
presentación; `funciones.py` contiene las validaciones y la lógica reutilizable
de cálculo y gestión.

## Requisitos y ejecución

Se necesita Python 3.10 o posterior. El proyecto no utiliza dependencias
externas.

Desde la carpeta raíz del repositorio:

```powershell
python Proyecto_AsistentePersonal\main.py
```

O, desde esta carpeta:

```powershell
python main.py
```

El programa vuelve al menú principal después de cada operación y termina al
seleccionar la opción 8.

## Opciones del menú

| Opción | Uso | Funciones principales |
| --- | --- | --- |
| 1. Gestión de compras | Calcula subtotal, descuento, IVA y total de una compra. | `calcular_compra` |
| 2. Gestión económica | Suma gastos, compara gastos con un presupuesto y reparte una cuenta. | `evaluar_presupuesto`, `sumar_gastos`, `repartir_gastos` |
| 3. Conversores | Convierte temperaturas, minutos y kilómetros. | `celsius_a_fahrenheit`, `fahrenheit_a_celsius`, `minutos_a_horas`, `minutos_a_segundos`, `kilometros_a_millas`, `kilometros_a_metros` |
| 4. Agenda de contactos | Muestra contactos ordenados, busca por coincidencia parcial y permite añadir contactos durante la ejecución. | `ordenar_contactos`, `buscar_contactos` |
| 5. Gestión de productos | Busca y registra artículos, establece o repone existencias y muestra alertas de stock bajo. | `buscar_productos`, `registrar_producto`, `actualizar_stock`, `reponer_stock`, `productos_stock_bajo` |
| 6. Utilidades matemáticas | Calcula factorial, términos de Fibonacci y el máximo común divisor. | `factorial`, `fibonacci`, `mcd` |
| 7. Análisis de información | Calcula mínimo, máximo y media, o filtra valores por un límite. | `estadisticas`, `filtrar_mayores_que` |
| 8. Salir | Finaliza el bucle del menú de forma controlada. | `main` |

La agenda y el inventario comienzan con datos de ejemplo definidos en
`main.py`. Los cambios que se hagan mientras se ejecuta el programa se
mantienen durante esa sesión; al cerrar y volver a iniciar, se cargan de nuevo
los datos iniciales. Puedes personalizar esos ejemplos antes de ejecutar la
aplicación.

## Validaciones

Las funciones `pedir_float`, `pedir_entero` y `pedir_texto` vuelven a solicitar
el dato cuando la entrada no es válida. `pedir_float` acepta coma o punto como
separador decimal. También se controlan precios, cantidades y distancias
negativas, descuentos fuera del intervalo de 0 a 100, el reparto entre cero
personas, las búsquedas sin coincidencias y las listas vacías para estadísticas.
Factorial y Fibonacci están limitados para evitar cálculos recursivos demasiado
grandes.

## Correspondencia con los requisitos técnicos

| Requisito | Ejemplo en el código |
| --- | --- |
| Función sin parámetros | `mostrar_menu_principal()` |
| Parámetros obligatorios y opcionales | `calcular_compra(precio_unitario, cantidad, descuento=0.0, iva=21.0)` |
| Argumentos variables | `sumar_gastos(*gastos)` y `evaluar_presupuesto(presupuesto, *gastos)` |
| Argumentos con nombre variables | `registrar_movimiento(**datos)` |
| Retorno de varios resultados | `calcular_compra`, `evaluar_presupuesto` y `estadisticas` devuelven tuplas |
| Recursividad | `factorial`, `fibonacci` y `mcd` |
| Funciones lambda | `ordenar_contactos` ordena con `sorted`; `filtrar_mayores_que` filtra con `filter` |
| Validación de entradas | `pedir_float`, `pedir_entero` y `pedir_texto`, además de validaciones en las funciones de lógica |
| Menú repetible con salida | `main()` mantiene el menú hasta seleccionar la opción 8 |

## Archivos de prácticas independientes

Los módulos `AP_*.py` de la carpeta raíz ilustran los conceptos por separado y
se pueden ejecutar individualmente. La aplicación de esta carpeta reúne la
lógica reutilizable en `funciones.py` y la conecta con el usuario desde
`main.py`.
