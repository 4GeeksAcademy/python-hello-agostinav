# Especificación: Todo List CLI

## Funciones obligatorias

- `add_one_task(title)`: agregar un título no vacío a la lista activa.
- `print_list()`: mostrar las tareas en orden de inserción, numeradas desde 1, o indicar que la lista está vacía.
- `delete_task(number_to_delete)`: eliminar la tarea en la posición indicada si existe.
- `save_todos()`: guardar la lista activa en `todos.csv`.
- `load_todos()`: cargar las tareas guardadas en la lista activa.

La lista contiene textos y admite títulos duplicados. Se rechazan títulos vacíos o que solo contienen espacios, así como posiciones no numéricas, menores que 1 o fuera de la lista. Una eliminación inválida no modifica las tareas.

## Flujo y persistencia

El menú permite agregar tantas tareas como sea necesario, listar, eliminar, guardar, cargar y salir. La carga inicial es automática; cada alta o eliminación correcta intenta guardar automáticamente. Guardar y cargar también están disponibles como acciones explícitas. La carga manual requiere confirmación antes de reemplazar la lista.

El archivo usa UTF-8 y el módulo estándar `csv`: una columna por tarea, sin cabecera. Un archivo vacío representa una lista vacía. Se admiten títulos con comas, comillas y caracteres Unicode.

Si el archivo no existe al iniciar, se comienza con una lista vacía; si no existe durante una carga manual, se conserva la lista actual. Los errores de lectura, escritura, decodificación o formato se informan sin anunciar éxito. Una carga fallida no modifica la lista y un archivo que no pudo cargarse no se sobrescribe automáticamente. Si falla un guardado, las tareas permanecen en memoria y se informa que no se guardaron.

## Alcance

La aplicación funciona íntegramente en consola y usa exclusivamente la biblioteca estándar. Quedan fuera de alcance la edición, interfaces gráficas, API y bases de datos. Los 13 requisitos y sus evidencias se registran en `tasks.md`.