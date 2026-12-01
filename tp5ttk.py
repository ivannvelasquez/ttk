from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

app = ttk.Window(themename="flatly")
app.title("Gestión Académica - Diseño y Layouts")
app.geometry("920x600")
app.minsize(760, 500)

registros = []

var_nombre = ttk.StringVar()
var_apellido = ttk.StringVar()
var_curso = ttk.StringVar()
var_estado = ttk.StringVar(value="Estado: Listo")


def cambiar_seccion(seccion):
    lbl_titulo_seccion.configure(text=f"Gestión - {seccion}")
    var_estado.set(f"Estado: Sección '{seccion}' activa | Registros: {len(registros)}")


def guardar_registro():
    nombre = var_nombre.get().strip()
    apellido = var_apellido.get().strip()
    curso = var_curso.get().strip()

    if not nombre or not apellido or not curso:
        messagebox.showwarning("Validación", "Complete nombre, apellido y curso.")
        var_estado.set("Estado: Campos incompletos")
        return

    registros.append({"nombre": nombre, "apellido": apellido, "curso": curso})
    messagebox.showinfo("Guardado", "Registro guardado en memoria.")
    limpiar_registro()
    var_estado.set(f"Estado: Guardado | Total registros: {len(registros)}")


def limpiar_registro():
    var_nombre.set("")
    var_apellido.set("")
    var_curso.set("")
    entry_nombre.focus()
    var_estado.set(f"Estado: Formulario limpio | Total registros: {len(registros)}")


principal = ttk.Frame(app, padding=10)
principal.pack(fill=BOTH, expand=True)

header = ttk.Frame(principal, padding=12)
header.pack(fill=X)
ttk.Label(header, text="SISTEMA DE GESTIÓN ACADÉMICA", font=("Arial", 18, "bold")).pack(side=LEFT)
ttk.Label(header, text="Etapa 5 - Layouts", bootstyle=SECONDARY).pack(side=RIGHT)

cuerpo = ttk.Frame(principal)
cuerpo.pack(fill=BOTH, expand=True, pady=10)

menu_lateral = ttk.Frame(cuerpo, padding=10)
menu_lateral.pack(side=LEFT, fill=Y, padx=(0, 10))
ttk.Label(menu_lateral, text="NAVEGACIÓN", font=("Arial", 11, "bold")).pack(pady=(0, 10))

for opcion in ("Inicio", "Alumnos", "Cursos", "Reportes"):
    ttk.Button(
        menu_lateral,
        text=opcion,
        bootstyle=SECONDARY,
        command=lambda s=opcion: cambiar_seccion(s),
    ).pack(fill=X, pady=4)

area_trabajo = ttk.Frame(cuerpo, padding=20)
area_trabajo.pack(side=LEFT, fill=BOTH, expand=True)
area_trabajo.columnconfigure(1, weight=1)

lbl_titulo_seccion = ttk.Label(area_trabajo, text="Gestión - Alumnos", font=("Arial", 15, "bold"))
lbl_titulo_seccion.grid(row=0, column=0, columnspan=2, sticky=W, pady=(0, 15))

ttk.Label(area_trabajo, text="Nombre:").grid(row=1, column=0, sticky=W, padx=8, pady=8)
entry_nombre = ttk.Entry(area_trabajo, textvariable=var_nombre)
entry_nombre.grid(row=1, column=1, sticky=EW, padx=8, pady=8)

ttk.Label(area_trabajo, text="Apellido:").grid(row=2, column=0, sticky=W, padx=8, pady=8)
entry_apellido = ttk.Entry(area_trabajo, textvariable=var_apellido)
entry_apellido.grid(row=2, column=1, sticky=EW, padx=8, pady=8)

ttk.Label(area_trabajo, text="Curso:").grid(row=3, column=0, sticky=W, padx=8, pady=8)
ttk.Combobox(
    area_trabajo,
    textvariable=var_curso,
    values=["Python", "Java", "HTML/CSS", "Bases de Datos"],
    state="readonly",
).grid(row=3, column=1, sticky=EW, padx=8, pady=8)

frame_botones = ttk.Frame(area_trabajo)
frame_botones.grid(row=4, column=0, columnspan=2, sticky=W, pady=20)

ttk.Button(
    frame_botones,
    text="Guardar",
    bootstyle=SUCCESS,
    command=guardar_registro,
).pack(side=LEFT, padx=(0, 8))

ttk.Button(
    frame_botones,
    text="Limpiar",
    bootstyle=WARNING,
    command=limpiar_registro,
).pack(side=LEFT, padx=8)

ttk.Button(
    frame_botones,
    text="Salir",
    bootstyle=DANGER,
    command=app.destroy,
).pack(side=LEFT, padx=8)

footer = ttk.Frame(principal, padding=8)
footer.pack(fill=X)
ttk.Label(footer, textvariable=var_estado).pack(side=LEFT)

app.mainloop()