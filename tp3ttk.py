import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.widgets import DateEntry


def validar_formulario():
    if not nombre_var.get().strip():
        lbl_resultado.configure(text="Error: Debe ingresar el nombre.", bootstyle=DANGER)
        return False
    if not apellido_var.get().strip():
        lbl_resultado.configure(text="Error: Debe ingresar el apellido.", bootstyle=DANGER)
        return False
    if not curso_var.get().strip():
        lbl_resultado.configure(text="Error: Debe seleccionar un curso.", bootstyle=DANGER)
        return False
    if not acepta_var.get():
        lbl_resultado.configure(
            text="Error: Debe aceptar las condiciones.",
            bootstyle=DANGER,
        )
        return False

    try:
        _ = edad_var.get()
    except Exception:
        lbl_resultado.configure(text="Error: La edad debe ser un número entero.", bootstyle=DANGER)
        return False

    return True


def procesar_inscripcion():
    if not validar_formulario():
        return

    intereses = []
    if interes_python.get():
        intereses.append("Python")
    if interes_java.get():
        intereses.append("Java")
    if interes_sql.get():
        intereses.append("SQL")

    texto_intereses = ", ".join(intereses) if intereses else "Ninguno"
    fecha_str = fecha_inscripcion.entry.get()

    resumen = (
        f"Estudiante: {nombre_var.get().strip()} {apellido_var.get().strip()}\n"
        f"Edad: {edad_var.get()} | Curso: {curso_var.get()} | Turno: {turno_var.get()}\n"
        f"Intereses: {texto_intereses} | Fecha: {fecha_str}"
    )
    lbl_resultado.configure(text=resumen, bootstyle=SUCCESS)


def limpiar_formulario():
    nombre_var.set("")
    apellido_var.set("")
    edad_var.set(18)
    curso_var.set("")
    turno_var.set("Mañana")
    interes_python.set(False)
    interes_java.set(False)
    interes_sql.set(False)
    acepta_var.set(False)
    lbl_resultado.configure(text="", bootstyle=DEFAULT)


ventana = ttk.Window(title="Inscripción de Estudiante", themename="flatly")
ventana.geometry("660x560")

nombre_var = ttk.StringVar()
apellido_var = ttk.StringVar()
edad_var = ttk.IntVar(value=18)
curso_var = ttk.StringVar()
turno_var = ttk.StringVar(value="Mañana")
interes_python = ttk.BooleanVar(value=False)
interes_java = ttk.BooleanVar(value=False)
interes_sql = ttk.BooleanVar(value=False)
acepta_var = ttk.BooleanVar(value=False)

frame = ttk.Frame(ventana, padding=20)
frame.pack(fill=BOTH, expand=True)

ttk.Label(
    frame,
    text="INSCRIPCIÓN DE ESTUDIANTE",
    font=("Arial", 16, "bold"),
).grid(row=0, column=0, columnspan=2, pady=(0, 15))

ttk.Label(frame, text="Nombre:").grid(row=1, column=0, padx=10, pady=6, sticky=W)
ttk.Entry(frame, textvariable=nombre_var, width=35).grid(row=1, column=1, padx=10, pady=6, sticky=EW)

ttk.Label(frame, text="Apellido:").grid(row=2, column=0, padx=10, pady=6, sticky=W)
ttk.Entry(frame, textvariable=apellido_var, width=35).grid(row=2, column=1, padx=10, pady=6, sticky=EW)

ttk.Label(frame, text="Edad:").grid(row=3, column=0, padx=10, pady=6, sticky=W)
ttk.Entry(frame, textvariable=edad_var, width=35).grid(row=3, column=1, padx=10, pady=6, sticky=EW)

ttk.Label(frame, text="Curso:").grid(row=4, column=0, padx=10, pady=6, sticky=W)
ttk.Combobox(
    frame,
    textvariable=curso_var,
    values=["Python", "Java", "SQL", "Bases de Datos"],
    state="readonly",
    width=32,
).grid(row=4, column=1, padx=10, pady=6, sticky=EW)

ttk.Label(frame, text="Turno:").grid(row=5, column=0, padx=10, pady=6, sticky=W)
frame_turno = ttk.Frame(frame)
frame_turno.grid(row=5, column=1, padx=10, pady=6, sticky=W)
for turno in ("Mañana", "Tarde", "Noche"):
    ttk.Radiobutton(
        frame_turno,
        text=turno,
        variable=turno_var,
        value=turno,
    ).pack(side=LEFT, padx=(0, 12))

ttk.Label(frame, text="Intereses:").grid(row=6, column=0, padx=10, pady=6, sticky=W)
frame_intereses = ttk.Frame(frame)
frame_intereses.grid(row=6, column=1, padx=10, pady=6, sticky=W)
ttk.Checkbutton(frame_intereses, text="Python", variable=interes_python).pack(side=LEFT, padx=(0, 10))
ttk.Checkbutton(frame_intereses, text="Java", variable=interes_java).pack(side=LEFT, padx=(0, 10))
ttk.Checkbutton(frame_intereses, text="SQL", variable=interes_sql).pack(side=LEFT)

ttk.Label(frame, text="Fecha de inscripción:").grid(row=7, column=0, padx=10, pady=6, sticky=W)
fecha_inscripcion = DateEntry(frame, bootstyle=PRIMARY)
fecha_inscripcion.grid(row=7, column=1, padx=10, pady=6, sticky=W)

ttk.Checkbutton(
    frame,
    text="Acepto las condiciones de inscripción",
    variable=acepta_var,
    bootstyle=SUCCESS,
).grid(row=8, column=1, padx=10, pady=10, sticky=W)

frame_botones = ttk.Frame(frame)
frame_botones.grid(row=9, column=0, columnspan=2, pady=12)

ttk.Button(
    frame_botones,
    text="PROCESAR",
    command=procesar_inscripcion,
    bootstyle=PRIMARY,
    width=14,
).pack(side=LEFT, padx=6)

ttk.Button(
    frame_botones,
    text="LIMPIAR",
    command=limpiar_formulario,
    bootstyle=SECONDARY,
    width=14,
).pack(side=LEFT, padx=6)

lbl_resultado = ttk.Label(frame, text="", justify=LEFT, wraplength=580)
lbl_resultado.grid(row=10, column=0, columnspan=2, padx=10, pady=10, sticky=W)

ventana.mainloop()