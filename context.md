# Contexto: Todo List CLI

Una empresa de logística necesita gestionar tareas pendientes desde la terminal y conservarlas entre ejecuciones.

La plantilla contiene `main.py` y requiere Python 3.15 o superior. La aplicación utilizará una lista en memoria y solo la biblioteca estándar. No se modificarán los README originales ni se añadirán dependencias, edición de tareas, interfaces gráficas, API o bases de datos.

## Ejecución

Desde la raíz del proyecto, con Python 3.15 o superior:

```bash
uv run main.py
```

También puede ejecutarse con `python3 main.py` si `python3` apunta a una versión compatible. Las tareas se guardan en `todos.csv`, junto a `main.py`, independientemente del directorio desde el que se inicie el programa.