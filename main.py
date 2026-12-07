import csv
from pathlib import Path


todos = []
todos_file = Path(__file__).resolve().with_name("todos.csv")
can_save = True


def add_one_task(title):
	title = title.strip()
	if not title:
		print("El título no puede estar vacío.")
		return False
	todos.append(title)
	return True


def print_list():
	if not todos:
		print("No hay tareas pendientes.")
		return
	for number, title in enumerate(todos, start=1):
		print(f"{number}. {title}")


def delete_task(number_to_delete):
	if not isinstance(number_to_delete, int) or not 1 <= number_to_delete <= len(todos):
		print("Posición inválida.")
		return False
	todos.pop(number_to_delete - 1)
	return True


def save_todos():
	if not can_save:
		print("No se puede guardar: el archivo no se pudo cargar. Corrígelo y vuelve a cargarlo.")
		return False
	try:
		with todos_file.open("w", encoding="utf-8", newline="") as file:
			writer = csv.writer(file)
			writer.writerows([title] for title in todos)
	except (OSError, UnicodeError, csv.Error) as error:
		print(f"No se pudieron guardar las tareas: {error}")
		return False
	print("Tareas guardadas.")
	return True


def load_todos():
	global can_save
	try:
		with todos_file.open("r", encoding="utf-8", newline="") as file:
			rows = list(csv.reader(file, strict=True))
		if any(len(row) != 1 or not row[0].strip() for row in rows):
			raise ValueError("El archivo debe tener un título no vacío por fila.")
	except FileNotFoundError:
		can_save = True
		print("No existe un archivo de tareas; se conserva la lista actual.")
		return False
	except (OSError, UnicodeError, csv.Error, ValueError) as error:
		can_save = False
		print(f"No se pudieron cargar las tareas: {error}")
		return False
	todos[:] = [row[0] for row in rows]
	can_save = True
	print("Tareas cargadas.")
	return True


def main():
	load_todos()
	while True:
		print("\n1. Agregar tarea\n2. Listar tareas\n3. Eliminar tarea")
		print("4. Guardar tareas\n5. Cargar tareas\n6. Salir")
		try:
			option = input("Elige una opción: ").strip()
			if option == "1":
				if add_one_task(input("Título: ")):
					save_todos()
			elif option == "2":
				print_list()
			elif option == "3":
				try:
					number = int(input("Posición a eliminar: "))
				except ValueError:
					print("Posición inválida.")
					continue
				if delete_task(number):
					save_todos()
			elif option == "4":
				save_todos()
			elif option == "5":
				confirmation = input("¿Reemplazar la lista actual? (s/n): ").strip().lower()
				if confirmation == "s":
					load_todos()
			elif option == "6":
				break
			else:
				print("Opción inválida.")
		except EOFError:
			print("\nFin de la entrada.")
			break


if __name__ == "__main__":
	main()