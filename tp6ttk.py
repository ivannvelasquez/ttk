from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

app = ttk.Window(title="Sistema Académico Multicapa", themename="flatly")
app.geometry("720x480")

alumnos = []
configuracion = {"tema": "flatly", "usuario": "Administrador"}

ventana_alumnos = None
ventana_cursos = None
ventana_config = None
ventana_acerca = None


def abrir_nuevo_alumno():
    dialogo = ttk.Toplevel(app)
    dialogo.title("Nuevo Alumno")
    dialogo.geometry("420x260")
    dialogo.transient(app)
    dialogo.grab_set()

    var_nom = ttk.StringVar()
    var_ape = ttk.StringVar()
    var_cur = ttk.StringVar()

    frame = ttk.Frame(dialogo, padding=20)
    frame.pack(fill=BOTH, expand=True)
    frame.columnconfigure(1, weight=1)

    ttk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky=W, pady=6)
    ttk.Entry(frame, textvariable=var_nom).grid(row=0, column=1, sticky=EW, pady=6)

    ttk.Label(frame, text="Apellido:").grid(row=1, column=0, sticky=W, pady=6)
    ttk.Entry(frame, textvariable=var_ape).grid(row=1, column=1, sticky=EW, pady=6)

    ttk.Label(frame, text="Curso:").grid(row=2, column=0, sticky=W, pady=6)
    ttk.Combobox(
        frame,
        textvariable=var_cur,
        values=["Python", "Java", "HTML/CSS"],
        state="readonly",
    ).grid(row=2, column=1, sticky=EW, pady=6)

    def guardar():
        nom = var_nom.get().strip()
        ape = var_ape.get().strip()
        cur = var_cur.get().strip()
        if not nom or not ape or not cur:
            messagebox.showwarning("Validación", "Complete todos los campos.", parent=dialogo)
            return
        alumnos.append({"nombre": nom, "apellido": ape, "curso": cur})
        messagebox.showinfo("Registro", "Alumno registrado.", parent=dialogo)
        dialogo.destroy()

    btns = ttk.Frame(frame)
    btns.grid(row=3, column=0, columnspan=2, pady=18)
    ttk.Button(btns, text="Guardar", bootstyle=SUCCESS, command=guardar).pack(side=LEFT, padx=5)
    ttk.Button(btns, text="Cancelar", bootstyle=SECONDARY, command=dialogo.destroy).pack(side=LEFT, padx=5)


def abrir_ventana_alumnos():
    global ventana_alumnos
    if ventana_alumnos is not None and ventana_alumnos.winfo_exists():
        ventana_alumnos.focus_force()
        return

    ventana_alumnos = ttk.Toplevel(app)
    ventana_alumnos.title("Alumnos Registrados")
    ventana_alumnos.geometry("540x380")
    ventana_alumnos.transient(app)

    frame = ttk.Frame(ventana_alumnos, padding=20)
    frame.pack(fill=BOTH, expand=True)

    ttk.Label(frame, text="Listado de Alumnos", font=("Arial", 15, "bold")).pack(pady=(0, 10))
    lbl_lista = ttk.Label(frame, text="", justify=LEFT)
    lbl_lista.pack(fill=BOTH, expand=True)

    def refrescar():
        if not alumnos:
            lbl_lista.configure(text="No hay alumnos cargados.")
        else:
            texto = "\n".join(
                f"{i + 1}. {a['nombre']} {a['apellido']} - {a['curso']}"
                for i, a in enumerate(alumnos)
            )
            lbl_lista.configure(text=texto)

    def editar_primero():
        if not alumnos:
            messagebox.showwarning("Edición", "No hay alumnos para editar.", parent=ventana_alumnos)
            return
        abrir_edicion_alumno(0, refrescar)

    refrescar()
    btns = ttk.Frame(frame)
    btns.pack(pady=10)
    ttk.Button(btns, text="Actualizar", bootstyle=INFO, command=refrescar).pack(side=LEFT, padx=5)
    ttk.Button(btns, text="Editar 1°", bootstyle=WARNING, command=editar_primero).pack(side=LEFT, padx=5)
    ttk.Button(btns, text="Cerrar", bootstyle=SECONDARY, command=ventana_alumnos.destroy).pack(side=LEFT, padx=5)


def abrir_edicion_alumno(indice, callback_refrescar):
    actual = alumnos[indice]
    dlg = ttk.Toplevel(app)
    dlg.title("Editar Alumno")
    dlg.geometry("400x230")
    dlg.transient(app)
    dlg.grab_set()

    var_nom = ttk.StringVar(value=actual["nombre"])
    var_ape = ttk.StringVar(value=actual["apellido"])

    frame = ttk.Frame(dlg, padding=20)
    frame.pack(fill=BOTH, expand=True)

    ttk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky=W, pady=6)
    ttk.Entry(frame, textvariable=var_nom).grid(row=0, column=1, pady=6)

    ttk.Label(frame, text="Apellido:").grid(row=1, column=0, sticky=W, pady=6)
    ttk.Entry(frame, textvariable=var_ape).grid(row=1, column=1, pady=6)

    def confirmar_cambios():
        nom = var_nom.get().strip()
        ape = var_ape.get().strip()
        if not nom or not ape:
            messagebox.showwarning("Validación", "Nombre y apellido obligatorios.", parent=dlg)
            return
        if messagebox.askyesno("Confirmar", "¿Guardar cambios?", parent=dlg):
            alumnos[indice]["nombre"] = nom
            alumnos[indice]["apellido"] = ape
            callback_refrescar()
            dlg.destroy()

    ttk.Button(frame, text="Guardar cambios", bootstyle=SUCCESS, command=confirmar_cambios).grid(
        row=2, column=0, columnspan=2, pady=15
    )


def abrir_ventana_cursos():
    global ventana_cursos
    if ventana_cursos is not None and ventana_cursos.winfo_exists():
        ventana_cursos.focus_force()
        return

    ventana_cursos = ttk.Toplevel(app)
    ventana_cursos.title("Cursos Disponibles")
    ventana_cursos.geometry("420x280")
    ventana_cursos.transient(app)

    frame = ttk.Frame(ventana_cursos, padding=20)
    frame.pack(fill=BOTH, expand=True)
    ttk.Label(frame, text="Cursos", font=("Arial", 15, "bold")).pack(pady=10)
    for curso in ("Python", "Java", "HTML/CSS", "Bases de Datos"):
        ttk.Label(frame, text=f"• {curso}").pack(anchor=W, pady=3)
    ttk.Button(frame, text="Cerrar", command=ventana_cursos.destroy).pack(pady=15)


def abrir_ventana_config():
    global ventana_config
    if ventana_config is not None and ventana_config.winfo_exists():
        ventana_config.focus_force()
        return

    ventana_config = ttk.Toplevel(app)
    ventana_config.title("Configuración")
    ventana_config.geometry("420x250")
    ventana_config.transient(app)
    ventana_config.grab_set()

    var_tema = ttk.StringVar(value=configuracion["tema"])
    var_user = ttk.StringVar(value=configuracion["usuario"])

    frame = ttk.Frame(ventana_config, padding=20)
    frame.pack(fill=BOTH, expand=True)

    ttk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky=W, pady=8)
    ttk.Entry(frame, textvariable=var_user).grid(row=0, column=1, pady=8)

    ttk.Label(frame, text="Tema:").grid(row=1, column=0, sticky=W, pady=8)
    ttk.Combobox(
        frame,
        textvariable=var_tema,
        values=["flatly", "darkly", "cosmo", "superhero"],
        state="readonly",
    ).grid(row=1, column=1, pady=8)

    def aplicar():
        configuracion["tema"] = var_tema.get()
        configuracion["usuario"] = var_user.get().strip() or "Usuario"
        app.style.theme_use(configuracion["tema"])
        lbl_usuario.configure(text=f"Usuario: {configuracion['usuario']}")
        ventana_config.destroy()

    ttk.Button(frame, text="Aplicar", bootstyle=PRIMARY, command=aplicar).grid(
        row=2, column=0, columnspan=2, pady=15
    )


def abrir_ventana_acerca():
    global ventana_acerca
    if ventana_acerca is not None and ventana_acerca.winfo_exists():
        ventana_acerca.focus_force()
        return

    ventana_acerca = ttk.Toplevel(app)
    ventana_acerca.title("Acerca de")
    ventana_acerca.geometry("380x220")
    ventana_acerca.transient(app)

    frame = ttk.Frame(ventana_acerca, padding=20)
    frame.pack(fill=BOTH, expand=True)
    ttk.Label(frame, text="Sistema Académico Multicapa", font=("Arial", 14, "bold")).pack(pady=8)
    ttk.Label(frame, text="Versión 1.0 - Etapa 6").pack(pady=4)
    ttk.Button(frame, text="Cerrar", command=ventana_acerca.destroy).pack(pady=15)


principal = ttk.Frame(app, padding=30)
principal.pack(fill=BOTH, expand=True)

ttk.Label(principal, text="MENÚ PRINCIPAL", font=("Arial", 20, "bold")).pack(pady=(0, 6))
lbl_usuario = ttk.Label(principal, text=f"Usuario: {configuracion['usuario']}", bootstyle=INFO)
lbl_usuario.pack(pady=(0, 18))

ttk.Button(principal, text="Nuevo alumno (Modal)", bootstyle=SUCCESS, command=abrir_nuevo_alumno).pack(
    fill=X, pady=5
)
ttk.Button(principal, text="Alumnos", bootstyle=PRIMARY, command=abrir_ventana_alumnos).pack(
    fill=X, pady=5
)
ttk.Button(principal, text="Cursos", bootstyle=INFO, command=abrir_ventana_cursos).pack(
    fill=X, pady=5
)
ttk.Button(principal, text="Configuración", bootstyle=SECONDARY, command=abrir_ventana_config).pack(
    fill=X, pady=5
)
ttk.Button(principal, text="Acerca de", bootstyle=LIGHT, command=abrir_ventana_acerca).pack(
    fill=X, pady=5
)
ttk.Button(principal, text="Salir", bootstyle=DANGER, command=app.destroy).pack(fill=X, pady=(15, 0))

app.mainloop()