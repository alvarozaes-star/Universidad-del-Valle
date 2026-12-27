# Banco UV — Proyecto Final (Análisis y Diseño de Algoritmos)

Sistema educativo en Python 3 que integra persistencia en **SQlite**, una **lista doblemente enlazada** en memoria, **búsqueda lineal y binaria** con conteo de pasos, **Merge Sort** propio (sin sorted() ni list.sort()) con exportación a CSV, análisis teórico con el **Teorema Maestro**  y operaciones opcionales de depósito/retiro con historial.

## Presentado por:
-  ALVARO ESTEBAN PULIDO ZAMORA — Código 202561409
-  Grupo: DESARROLLO DE SOFTWARE, 6 SEMESTRE

## Requisitos
- Python 3.10 o superior.
- Solo librería estándar de Python (**sqlite3, csv, math, dataclasses, pathlib, typing**). No requiere pip install.

## Estructura del proyecto
proyecto_banco_uv/
├── README.md
├── main.py
├── lista_doble.py
├── busquedas.py
├── merge_sort.py
├── analisis_teorico.py
├── teorema_maestro.py
├── db/
│   ├── __init__.py
│   ├── crear_bd.py
│   └── sql/
│       ├── banco_tabla.sql
│       └── banco_datos.sql
└── salida/
    └── clientes_ordenados.csv

## Ejecución paso a paso

### Windows (PowerShell / CMD / Terminal de VS Code)
1. Ubícate en la carpeta del proyecto:
   cd proyecto_banco_uv
2. Ejecuta el menú principal:
   python main.py

### macOS / Linux
1. Ubícate en la carpeta del proyecto:
   cd proyecto_banco_uv
2. Ejecuta el menú principal:
   python3 main.py

## Regenerar la base de datos desde cero
Si necesitas borrar y reconstruir `db/banco.db` con el esquema, datos iniciales y al menos 55 clientes:
- Windows: `del db\banco.db && python db\crear_bd.py`
- macOS/Linux: `rm -f db/banco.db && python3 db/crear_bd.py`

## Flujo rápido de prueba (checklist)
- **BD y carga:** al iniciar `main.py`, se crea `db/banco.db` y se cargan los clientes con cuentas `AHORROS` y `CORRIENTE` en la lista doble.
- **Opción 1:** recorrer adelante y atrás.
- **Opción 2:** consultar un cliente por documento y el numero de cuenta, Solo se muestra los primeros clientes y los ultimos   clientes.
 
  **NOTA**: No confunda el numero de cuenta con el numero de cedula, numero de cuenta: AH-100001 , cedula: 10010001

- **Opción 3 y 4:** insertar un cliente nuevo y probar eliminación con confirmación `s/n` (verificando que `n` cancela).
- **Opción 5:** ejecutar búsqueda lineal y binaria con conteo de pasos y tabla empírica.
- **Opción 6:** ordenar con Merge Sort propio y verificar `salida/clientes_ordenados.csv`.
- **Opción 7:** imprimir recurrencias y casos del Teorema Maestro.
- **Opción 8:** registrar depósito/retiro y revisar historial.