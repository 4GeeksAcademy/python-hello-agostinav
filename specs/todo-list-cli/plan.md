# Plan técnico

1. Documentar el contexto, los contratos, este diseño y las tareas antes de implementar.
2. Mantener una lista compartida de títulos en `main.py`. Usar las cinco firmas obligatorias y proteger el menú con `if __name__ == "__main__"`.
3. Implementar un menú en bucle que valide la entrada y convierta las posiciones visibles, desde 1, a índices de la lista.
4. Leer y escribir `todos.csv` junto a `main.py` mediante `csv.reader` y `csv.writer`, con `encoding="utf-8"` y `newline=""`. Validar la carga en una lista temporal antes de sustituir la lista activa.
5. Cargar al iniciar y guardar tras cambios correctos. Si falla la carga de un archivo existente, impedir su sobrescritura automática; informar los errores y conservar la lista en memoria.
6. Comprobar las funciones y dos ejecuciones reales de la CLI con datos aislados; registrar los resultados en la matriz de `tasks.md`.