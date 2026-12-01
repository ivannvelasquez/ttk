import json
from pathlib import Path
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

ARCHIVO = Path("alumnos.json")
alumnos = []
proximo_id = 1


def cargar_datos():
    global alumnos, proximo_id
    if not ARCHIVO.exists():
        alumnos = []
        proximo_id = 1
        return
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if not isinstance(datos, list):
            raise ValueError("El archivo debe contener una lista de alumnos.")
        alumnos = datos
        if alumnos:
            proximo_id = max(int(a["id"]) for a in alumnos) + 1
        else:
            proximo_id = 1
    except (json.JSONDecodeError, OSError, KeyError, TypeError, ValueError):
        messagebox.showerror("Error", "No se pudo cargar el archivo JSON.")
        alumnos = []
        proximo_id = 1


def guardar_datos():
    try:
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(alumnos, archivo, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        messagebox.showerror("Error", f"No se pudieron guardar los datos.\n{error}")
        return False


def cargar_tabla(registros=None):
    for item in tabla.get_children():
        tabla.delete(item)
    datos = alumnos if registros is None else registros
    for alumno in datos:
        tabla.insert(
            "",
            END,
            iid=str(alumno["id"]),
            values=(
                alumno["id"],
                alumno["nombre"],
                alumno["apellido"],
                alumno["curso"],
            ),
        )


def limpiar_formulario():
    nombre_var.set("")
    apellido_var.set("")
    curso_var.set("")
    tabla.selection_remove(tabla.selection())
    entry_nombre.focus()


def agregar():
    global proximo_id
    nombre = nombre_var.get().strip()
    apellido = apellido_var.get().strip()
    curso = curso_var.get().strip()

    if not nombre or not apellido or not curso:
        messagebox.showwarning("Validación", "Complete todos los campos.")
        return

    alumno = {
        "id": proximo_id,
        "nombre": nombre,
        "apellido": apellido,
        "curso": curso,
    }
    alumnos.append(alumno)
    if guardar_datos():
        proximo_id += 1
        cargar_tabla()
        limpiar_formulario()
        messagebox.showinfo("Alta", "Alumno agregado correctamente.")


def seleccionar(event=None):
    sel = tabla.selection()
    if not sel:
        return
    valores = tabla.item(sel[0], "values")
    nombre_var.set(valores[1])
    apellido_var.set(valores[2])
    curso_var.set(valores[3])


def modificar():
    sel = tabla.selection()
    if not sel:
        messagebox.showwarning("Modificar", "Seleccione un alumno de la tabla.")
        return

    id_alumno = int(sel[0])
    nombre = nombre_var.get().strip()
    apellido = apellido_var.get().strip()
    curso = curso_var.get().strip()

    if not nombre or not apellido or not curso:
        messagebox.showwarning("Validación", "Complete todos los campos.")
        return

    for alumno in alumnos:
        if alumno["id"] == id_alumno:
            alumno["nombre"] = nombre
            alumno["apellido"] = apellido
            alumno["curso"] = curso
            break

    if guardar_datos():
        cargar_tabla()
        limpiar_formulario()
        messagebox.showinfo("Modificar", "Alumno modificado correctamente.")


def eliminar():
    sel = tabla.selection()
    if not sel:
        messagebox.showwarning("Eliminar", "Seleccione un alumno de la tabla.")
        return

    if not messagebox.askyesno("Confirmar", "¿Desea eliminar el alumno seleccionado?"):
        return

    id_alumno = int(sel[0])
    for alumno in alumnos:
        if alumno["id"] == id_alumno:
            alumnos.remove(alumno)
            break

    if guardar_datos():
        cargar_tabla()
        limpiar_formulario()
        messagebox.showinfo("Eliminar", "Alumno eliminado correctamente.")


def buscar(event=None):
    texto = busqueda_var.get().strip().lower()
    if not texto:
        cargar_tabla()
        return
    filtrados = [
        alumno
        for alumno in alumnos
        if texto in alumno["nombre"].lower()
        or texto in alumno["apellido"].lower()
        or texto in alumno["curso"].lower()
    ]
    cargar_tabla(filtrados)


def limpiar_busqueda():
    busqueda_var.set("")
    cargar_tabla()


app = ttk.Window(title="Sistema Académico Persistente - JSON", themename="flatly")
app.geometry("900x600")
app.minsize(750, 500)

nombre_var = ttk.StringVar()
apellido_var = ttk.StringVar()
curso_var = ttk.StringVar()
busqueda_var = ttk.StringVar()

cargar_datos()

notebook = ttk.Notebook(app)
notebook.pack(fill=BOTH, expand=True, padx=10, pady=10)

tab_alumnos = ttk.Frame(notebook, padding=15)
tab_info = ttk.Frame(notebook, padding=20)
notebook.add(tab_alumnos, text="Gestión de Alumnos")
notebook.add(tab_info, text="Información / Persistencia")

formulario = ttk.LabelFrame(tab_alumnos, text="Datos del alumno", padding=15)
formulario.pack(fill=X, pady=(0, 10))
formulario.columnconfigure(1, weight=1)
formulario.columnconfigure(3, weight=1)

ttk.Label(formulario, text="Nombre:").grid(row=0, column=0, padx=6, pady=6, sticky=W)
entry_nombre = ttk.Entry(formulario, textvariable=nombre_var)
entry_nombre.grid(row=0, column=1, padx=6, pady=6, sticky=EW)

ttk.Label(formulario, text="Apellido:").grid(row=0, column=2, padx=6, pady=6, sticky=W)
entry_apellido = ttk.Entry(formulario, textvariable=apellido_var)
entry_apellido.grid(row=0, column=3, padx=6, pady=6, sticky=EW)

ttk.Label(formulario, text="Curso:").grid(row=1, column=0, padx=6, pady=6, sticky=W)
combo_curso = ttk.Combobox(
    formulario,
    textvariable=curso_var,
    values=["Python", "Java", "HTML/CSS", "Bases de Datos", "1°A", "2°A", "3°A"],
    state="readonly",
)
combo_curso.grid(row=1, column=1, padx=6, pady=6, sticky=EW)

botones = ttk.Frame(tab_alumnos)
botones.pack(fill=X, pady=5)
ttk.Button(botones, text="Agregar", bootstyle=SUCCESS, command=agregar).pack(side=LEFT, padx=4)
ttk.Button(botones, text="Modificar", bootstyle=WARNING, command=modificar).pack(side=LEFT, padx=4)
ttk.Button(botones, text="Eliminar", bootstyle=DANGER, command=eliminar).pack(side=LEFT, padx=4)
ttk.Button(botones, text="Limpiar", bootstyle=SECONDARY, command=limpiar_formulario).pack(side=LEFT, padx=4)

busqueda = ttk.Frame(tab_alumnos)
busqueda.pack(fill=X, pady=10)
ttk.Label(busqueda, text="Buscar:").pack(side=LEFT, padx=5)
entry_busqueda = ttk.Entry(busqueda, textvariable=busqueda_var)
entry_busqueda.pack(side=LEFT, fill=X, expand=True, padx=5)
ttk.Button(busqueda, text="Buscar", bootstyle=INFO, command=buscar).pack(side=LEFT, padx=4)
ttk.Button(busqueda, text="Mostrar todos", command=limpiar_busqueda).pack(side=LEFT, padx=4)

tabla = ttk.Treeview(
    tab_alumnos,
    columns=("id", "nombre", "apellido", "curso"),
    show="headings",
    selectmode="browse",
)
tabla.heading("id", text="ID")
tabla.heading("nombre", text="Nombre")
tabla.heading("apellido", text="Apellido")
tabla.heading("curso", text="Curso")
tabla.column("id", width=60, anchor=CENTER)
tabla.column("nombre", width=180)
tabla.column("apellido", width=180)
tabla.column("curso", width=150, anchor=CENTER)
tabla.pack(fill=BOTH, expand=True)
tabla.bind("<<TreeviewSelect>>", seleccionar)

ttk.Label(tab_info, text="Persistencia con JSON", font=("Arial", 16, "bold")).pack(pady=(10, 10))
ttk.Label(
    tab_info,
    text=(
        f"Archivo utilizado: {ARCHIVO.resolve()}\n"
        "Los registros se mantienen en memoria durante la ejecución y se guardan en alumnos.json "
        "con codificación UTF-8 tras cada alta, modificación o baja."
    ),
    justify=CENTER,
).pack(pady=10)

cargar_tabla()
entry_nombre.focus()

app.mainloop()