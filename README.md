# Asistente Personal en Python

Proyecto de consola para practicar funciones de Python mediante operaciones
cotidianas: compras, presupuestos, conversiones, agenda, inventario, cálculos
matemáticos y análisis de números.

La aplicación integrada está en `Proyecto_AsistentePersonal/`. Los scripts
`AP_*.py` de la raíz son prácticas independientes de los conceptos utilizados
en el proyecto. Para conocer las opciones del menú, sus funciones, las
validaciones y los requisitos técnicos, consulta la
[guía de la aplicación](Proyecto_AsistentePersonal/README.md).

## Estructura

```text
.
├── README.md
├── AP_SinParametros.py
├── AP_UnParametro.py
├── AP_VariosParametros.py
├── AP_Listas_Diccionarios.py
├── AP_Recursividad.py
├── APLambda.py
└── Proyecto_AsistentePersonal/
    ├── main.py
    ├── funciones.py
    └── README.md
```

## Requisitos

- Python 3.10 o posterior.
- No se necesitan paquetes externos.

## Ejecutar la aplicación

Desde la carpeta raíz del repositorio:

```powershell
python Proyecto_AsistentePersonal\main.py
```

También puedes ejecutar las prácticas individualmente. Por ejemplo:

```powershell
python AP_SinParametros.py
python AP_UnParametro.py
python AP_VariosParametros.py
python AP_Listas_Diccionarios.py
python AP_Recursividad.py
python APLambda.py
```

Los nombres y datos iniciales de la agenda y el inventario se pueden
personalizar en `Proyecto_AsistentePersonal/main.py`.
