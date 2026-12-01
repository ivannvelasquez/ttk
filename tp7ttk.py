from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

app = ttk.Window(title="Gestión Académica - CRUD en Memoria", themename="flatly")
app.geometry("920x620")

alumnos = []
proximo_id = 1

nombre_var = ttk.StringVar()
apellido_var = ttk.StringVar()
curso_var = ttk.StringVar()
busqueda_var = ttk.StringVar()
filtro_curso_var = ttk.StringVar(value="Todos")


def limpiar_formulario():
    nombre_var.set("")
    apellido_var.set("")
    curso_var.set("")
    tabla.selection_remove(tabla.selection())
    entry_nombre.focus()


def cargar_tabla(registros=None):
    for item in tabla.get_children():
        tabla.delete(item)
    datos = alumnos if registros is None else registros
    for alumno in datos:
        tabla.insert(
            "",
            END,
            iid=str(alumno["id"]),
            values=(alumno["id"], alumno["nombre"], alumno["apellido"], alumno["curso"]),
        )


def agregar():
    global proximo_id
    nombre = nombre_var.get().strip()
    apellido = apellido_var.get().strip()
    curso = curso_var.get().strip()

    if not nombre or not apellido or not curso:
        messagebox.showwarning("Validación", "Complete todos los campos.")
        return

    alumnos.append({
        "id": proximo_id,
        "nombre": nombre,
        "apellido": apellido,
        "curso": curso,
    })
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

    cargar_tabla()
    limpiar_formulario()
    messagebox.showinfo("Eliminar", "Alumno eliminado correctamente.")


def aplicar_filtros(event=None):
    texto = busqueda_var.get().strip().lower()
    curso_filtro = filtro_curso_var.get()

    filtrados = []
    for alumno in alumnos:
        coincide_curso = curso_filtro == "Todos" or alumno["curso"] == curso_filtro
        coincide_texto = (
            not texto
            or texto in alumno["nombre"].lower()
            or texto in alumno["apellido"].lower()
            or texto in alumno["curso"].lower()
        )
        if coincide_curso and coincide_texto:
            filtrados.append(alumno)

    cargar_tabla(filtrados)


def limpiar_filtros():
    busqueda_var.set("")
    filtro_curso_var.set("Todos")
    cargar_tabla()


notebook = ttk.Notebook(app)
notebook.pack(fill=BOTH, expand=True, padx=10, pady=10)

tab_gestion = ttk.Frame(notebook, padding=15)
tab_consulta = ttk.Frame(notebook, padding=15)
tab_ayuda = ttk.Frame(notebook, padding=15)

notebook.add(tab_gestion, text="Gestión de Alumnos")
notebook.add(tab_consulta, text="Búsqueda y Filtros")
notebook.add(tab_ayuda, text="Información / Ayuda")

form = ttk.LabelFrame(tab_gestion, text="Datos del alumno", padding=15)
form.pack(fill=X)
form.columnconfigure(1, weight=1)

ttk.Label(form, text="Nombre:").grid(row=0, column=0, sticky=W, padx=6, pady=6)
entry_nombre = ttk.Entry(form, textvariable=nombre_var)
entry_nombre.grid(row=0, column=1, sticky=EW, padx=6, pady=6)

ttk.Label(form, text="Apellido:").grid(row=1, column=0, sticky=W, padx=6, pady=6)
entry_apellido = ttk.Entry(form, textvariable=apellido_var)
entry_apellido.grid(row=1, column=1, sticky=EW, padx=6, pady=6)

ttk.Label(form, text="Curso:").grid(row=2, column=0, sticky=W, padx=6, pady=6)
ttk.Combobox(
    form,
    textvariable=curso_var,
    values=["Python", "Java", "HTML/CSS", "Bases de Datos"],
    state="readonly",
).grid(row=2, column=1, sticky=EW, padx=6, pady=6)

btns = ttk.Frame(tab_gestion)
btns.pack(fill=X, pady=10)
ttk.Button(btns, text="Agregar", bootstyle=SUCCESS, command=agregar).pack(side=LEFT, padx=4)
ttk.Button(btns, text="Modificar", bootstyle=PRIMARY, command=modificar).pack(side=LEFT, padx=4)
ttk.Button(btns, text="Eliminar", bootstyle=DANGER, command=eliminar).pack(side=LEFT, padx=4)
ttk.Button(btns, text="Limpiar", bootstyle=SECONDARY, command=limpiar_formulario).pack(side=LEFT, padx=4)

filtros = ttk.LabelFrame(tab_consulta, text="Buscar y filtrar", padding=12)
filtros.pack(fill=X, pady=(0, 10))

ttk.Label(filtros, text="Buscar:").pack(side=LEFT, padx=4)
ttk.Entry(filtros, textvariable=busqueda_var, width=25).pack(side=LEFT, padx=4)

ttk.Label(filtros, text="Curso:").pack(side=LEFT, padx=(12, 4))
combo_filtro = ttk.Combobox(
    filtros,
    textvariable=filtro_curso_var,
    values=["Todos", "Python", "Java", "HTML/CSS", "Bases de Datos"],
    state="readonly",
    width=15,
)
combo_filtro.pack(side=LEFT, padx=4)
combo_filtro.bind("<<ComboboxSelected>>", aplicar_filtros)

ttk.Button(filtros, text="Buscar", bootstyle=INFO, command=aplicar_filtros).pack(side=LEFT, padx=4)
ttk.Button(filtros, text="Mostrar todos", command=limpiar_filtros).pack(side=LEFT, padx=4)

tabla = ttk.Treeview(
    tab_consulta,
    columns=("id", "nombre", "apellido", "curso"),
    show="headings",
    selectmode="browse",
)
for col, titulo, ancho in (
    ("id", "ID", 60),
    ("nombre", "Nombre", 180),
    ("apellido", "Apellido", 180),
    ("curso", "Curso", 150),
):
    tabla.heading(col, text=titulo)
    tabla.column(col, width=ancho)
tabla.pack(fill=BOTH, expand=True)
tabla.bind("<<TreeviewSelect>>", seleccionar)

ttk.Label(
    tab_ayuda,
    text="CRUD de Alumnos en Memoria",
    font=("Arial", 16, "bold"),
).pack(pady=(20, 10))
ttk.Label(
    tab_ayuda,
    text="Los registros se almacenan en memoria durante la ejecución y se sincronizan con la tabla.",
).pack()

app.mainloop()