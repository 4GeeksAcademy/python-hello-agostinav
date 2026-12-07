# Tareas

- [x] T01: Crear y verificar `context.md` con restricciones e instrucciones de ejecución.
- [x] T02: Crear y verificar `spec.md` con contratos y criterios de aceptación.
- [x] T03: Crear y verificar `plan.md` con diseño y estrategia de verificación.
- [x] T04: Crear y verificar `tasks.md` con las seis tareas y la matriz de cumplimiento.
- [x] T05: Implementar y verificar las cinco funciones y el menú en `main.py`.
- [x] T06: Ejecutar las pruebas reales y completar la matriz con sus evidencias.

## Matriz de los 13 requisitos

| # | Requisito | Estado | Evidencia |
|---|---|---|---|
| 1 | Implementar `add_one_task(title)` | Verificado | Llamadas directas con títulos válidos y vacío |
| 2 | Implementar `print_list()` | Verificado | Salida directa con posiciones 1 y 2 |
| 3 | Implementar `delete_task(number_to_delete)` | Verificado | Eliminación directa de la segunda tarea |
| 4 | Implementar `save_todos()` | Verificado | Escritura y lectura de CSV temporal |
| 5 | Implementar `load_todos()` | Verificado | Recarga directa desde CSV temporal |
| 6 | Múltiples altas en una ejecución | Verificado | Dos altas consecutivas en la CLI |
| 7 | Experiencia por línea de comandos | Verificado | Menú ejecutado en procesos de terminal independientes |
| 8 | Alta correcta | Verificado | Lista activa comparada tras las altas |
| 9 | Lista ordenada y numerada | Verificado | Salida de la CLI comparada con el orden de entrada |
| 10 | Eliminación correcta | Verificado | Eliminación de la primera tarea y renumeración de la segunda |
| 11 | CSV reutilizable | Verificado | `csv.reader` recuperó comillas, coma y Unicode |
| 12 | Reconstrucción correcta | Verificado | Comparación tras recargar tareas y CSV vacío |
| 13 | Flujo CLI consistente | Verificado | Alta, listado, borrado, guardado, carga y segundo proceso |