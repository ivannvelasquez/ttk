import ttkbootstrap as ttk
from ttkbootstrap.constants import *

TEMAS_DISPONIBLES = ["flatly", "litera", "darkly", "superhero"]
contactos = []


def cambiar_tema(event=None):
    tema_elegido = combo_tema.get()
    if tema_elegido:
        app.style.theme_use(tema_elegido)
        lbl_tema_actual.configure(text=f"Tema actual: {tema_elegido}")


def actualizar_estado_botones():
    hay_seleccion = bool(listbox_contactos.curselection())
    estado = NORMAL if hay_seleccion else DISABLED
    btn_eliminar.configure(state=estado)


def agregar_contacto():
    nombre = var_nombre.get().strip()
    telefono = var_telefono.get().strip()
    if not nombre or not telefono:
        lbl_mensaje.configure(text="Complete nombre y teléfono.", bootstyle=WARNING)
        return

    contactos.append(f"{nombre} - {telefono}")
    refrescar_lista()
    var_nombre.set("")
    var_telefono.set("")
    lbl_mensaje.configure(text="Contacto agregado correctamente.", bootstyle=SUCCESS)


def eliminar_contacto():
    seleccion = listbox_contactos.curselection()
    if not seleccion:
        lbl_mensaje.configure(text="Seleccione un contacto para eliminar.", bootstyle=DANGER)
        return

    indice = seleccion[0]
    contactos.pop(indice)
    refrescar_lista()
    lbl_mensaje.configure(text="Contacto eliminado.", bootstyle=DANGER)


def limpiar_campos():
    var_nombre.set("")
    var_telefono.set("")
    listbox_contactos.selection_clear(0, END)
    actualizar_estado_botones()
    lbl_mensaje.configure(text="Campos limpiados.", bootstyle=INFO)


def refrescar_lista():
    listbox_contactos.delete(0, END)
    for item in contactos:
        listbox_contactos.insert(END, item)
    actualizar_estado_botones()


app = ttk.Window(title="Gestión de Contactos - Estilos", themename="flatly")
app.geometry("560x480")

var_nombre = ttk.StringVar()
var_telefono = ttk.StringVar()

frame_tema = ttk.Frame(app, padding=(15, 10))
frame_tema.pack(fill=X)

ttk.Label(frame_tema, text="Tema:").pack(side=LEFT, padx=(0, 8))
combo_tema = ttk.Combobox(
    frame_tema,
    values=TEMAS_DISPONIBLES,
    state="readonly",
    width=15,
)
combo_tema.set("flatly")
combo_tema.pack(side=LEFT)
combo_tema.bind("<<ComboboxSelected>>", cambiar_tema)

lbl_tema_actual = ttk.Label(frame_tema, text="Tema actual: flatly", bootstyle=INFO)
lbl_tema_actual.pack(side=RIGHT)

frame_form = ttk.LabelFrame(app, text="Nuevo contacto", padding=15)
frame_form.pack(fill=X, padx=15, pady=5)

ttk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky=W, pady=5, padx=5)
ttk.Entry(frame_form, textvariable=var_nombre, width=32).grid(row=0, column=1, pady=5, padx=5)

ttk.Label(frame_form, text="Teléfono:").grid(row=1, column=0, sticky=W, pady=5, padx=5)
ttk.Entry(frame_form, textvariable=var_telefono, width=32).grid(row=1, column=1, pady=5, padx=5)

frame_acciones = ttk.Frame(app, padding=(15, 8))
frame_acciones.pack(fill=X)

ttk.Button(
    frame_acciones,
    text="Guardar",
    command=agregar_contacto,
    bootstyle=PRIMARY,
).pack(side=LEFT, padx=4)

ttk.Button(
    frame_acciones,
    text="Limpiar",
    command=limpiar_campos,
    bootstyle=SECONDARY,
).pack(side=LEFT, padx=4)

btn_eliminar = ttk.Button(
    frame_acciones,
    text="Eliminar",
    command=eliminar_contacto,
    bootstyle=DANGER,
    state=DISABLED,
)
btn_eliminar.pack(side=LEFT, padx=4)

frame_lista = ttk.LabelFrame(app, text="Contactos registrados", padding=10)
frame_lista.pack(fill=BOTH, expand=True, padx=15, pady=5)

listbox_contactos = ttk.tk.Listbox(frame_lista, height=8)
listbox_contactos.pack(fill=BOTH, expand=True)
listbox_contactos.bind("<<ListboxSelect>>", lambda e: actualizar_estado_botones())

lbl_mensaje = ttk.Label(app, text="Listo.", bootstyle=INFO)
lbl_mensaje.pack(pady=(4, 12))

app.mainloop()