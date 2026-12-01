from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import (
    DANGER,
    DEFAULT,
    DISABLED,
    INFO,
    NORMAL,
    SECONDARY,
    SUCCESS,
)

app = ttk.Window(themename="flatly")
app.title("Sistema de Inscripción de Estudiantes")
app.geometry("580x560")

# Lista temporal preparada para futura persistencia
inscripciones = []

# Variables de control
nombre_var = ttk.StringVar()
apellido_var = ttk.StringVar()
edad_var = ttk.StringVar()
email_var = ttk.StringVar()
curso_var = ttk.StringVar()
modalidad_var = ttk.StringVar(value="Presencial")
acepta_var = ttk.BooleanVar(value=False)

# Contenedor principal
frame = ttk.Frame(app, padding=20)
frame.pack(fill="both", expand=True)

ttk.Label(
    frame,
    text="Sistema de Inscripción",
    font=("Arial", 18, "bold"),
).grid(row=0, column=0, columnspan=2, pady=(0, 15))

# Campos del formulario
ttk.Label(frame, text="Nombre:*").grid(row=1, column=0, sticky="w", pady=6)
entrada_nombre = ttk.Entry(frame, textvariable=nombre_var, width=36)
entrada_nombre.grid(row=1, column=1, sticky="ew", pady=6)

ttk.Label(frame, text="Apellido:*").grid(row=2, column=0, sticky="w", pady=6)
entrada_apellido = ttk.Entry(frame, textvariable=apellido_var, width=36)
entrada_apellido.grid(row=2, column=1, sticky="ew", pady=6)

ttk.Label(frame, text="Edad (16-100):*").grid(row=3, column=0, sticky="w", pady=6)
entrada_edad = ttk.Entry(frame, textvariable=edad_var, width=36)
entrada_edad.grid(row=3, column=1, sticky="ew", pady=6)

ttk.Label(frame, text="Email:*").grid(row=4, column=0, sticky="w", pady=6)
entrada_email = ttk.Entry(frame, textvariable=email_var, width=36)
entrada_email.grid(row=4, column=1, sticky="ew", pady=6)

ttk.Label(frame, text="Curso:*").grid(row=5, column=0, sticky="w", pady=6)
combo_curso = ttk.Combobox(
    frame,
    textvariable=curso_var,
    values=["Python", "Java", "JavaScript", "HTML/CSS", "Bases de Datos"],
    state="readonly",
    width=33,
)
combo_curso.grid(row=5, column=1, sticky="ew", pady=6)

# Modalidad (Radiobutton)
ttk.Label(frame, text="Modalidad:").grid(row=6, column=0, sticky="w", pady=6)
frame_modalidad = ttk.Frame(frame)
frame_modalidad.grid(row=6, column=1, sticky="w", pady=6)

ttk.Radiobutton(
    frame_modalidad,
    text="Presencial",
    variable=modalidad_var,
    value="Presencial",
).pack(side="left", padx=(0, 15))

ttk.Radiobutton(
    frame_modalidad,
    text="Virtual",
    variable=modalidad_var,
    value="Virtual",
).pack(side="left")

# Aceptación de términos (Checkbutton)
check_acepta = ttk.Checkbutton(
    frame,
    text="Acepto los términos y condiciones",
    variable=acepta_var,
    bootstyle="round-toggle",
)
check_acepta.grid(row=7, column=1, sticky="w", pady=10)


# --- Funciones de validación ---
def validar_obligatorios():
    nombre = nombre_var.get().strip()
    apellido = apellido_var.get().strip()
    email = email_var.get().strip()
    curso = curso_var.get().strip()

    if not nombre or not apellido or not email or not curso:
        return False, "Complete todos los campos obligatorios (Nombre, Apellido, Email y Curso)."
    if "@" not in email or "." not in email.split("@")[-1]:
        return False, "Ingrese un correo electrónico válido."
    return True, ""


def validar_edad():
    texto_edad = edad_var.get().strip()
    if not texto_edad:
        return False, "La edad es obligatoria."
    try:
        edad = int(texto_edad)
    except ValueError:
        return False, "La edad debe ser un número entero."
    if edad < 16 or edad > 100:
        return False, "La edad debe estar entre 16 y 100 años."
    return True, edad


def hay_datos_cargados():
    return any([
        nombre_var.get().strip(),
        apellido_var.get().strip(),
        edad_var.get().strip(),
        email_var.get().strip(),
        curso_var.get().strip(),
        acepta_var.get(),
    ])


# --- Eventos y control de estado ---
def actualizar_estado_guardar(event=None):
    campos_minimos = (
        nombre_var.get().strip() != ""
        and apellido_var.get().strip() != ""
        and edad_var.get().strip() != ""
        and email_var.get().strip() != ""
        and curso_var.get().strip() != ""
    )
    boton_guardar.configure(state=NORMAL if campos_minimos else DISABLED)


def al_perder_foco(event):
    widget = event.widget
    if not widget.get().strip():
        widget.configure(bootstyle=DANGER)
    else:
        widget.configure(bootstyle=DEFAULT)
    actualizar_estado_guardar()


def al_ganar_foco(event):
    event.widget.configure(bootstyle=INFO)


# --- Acciones de botones ---
def limpiar_campos(pedir_confirmacion=True):
    if pedir_confirmacion and hay_datos_cargados():
        confirmar = messagebox.askyesno(
            "Confirmar limpieza",
            "¿Desea borrar todos los datos ingresados en el formulario?",
        )
        if not confirmar:
            return

    nombre_var.set("")
    apellido_var.set("")
    edad_var.set("")
    email_var.set("")
    curso_var.set("")
    modalidad_var.set("Presencial")
    acepta_var.set(False)

    for entrada in (entrada_nombre, entrada_apellido, entrada_edad, entrada_email):
        entrada.configure(bootstyle=DEFAULT)

    actualizar_estado_guardar()
    entrada_nombre.focus()


def guardar_inscripcion():
    ok_oblig, msg_oblig = validar_obligatorios()
    if not ok_oblig:
        messagebox.showwarning("Campos incompletos", msg_oblig)
        return

    ok_edad, resultado_edad = validar_edad()
    if not ok_edad:
        messagebox.showerror("Edad inválida", resultado_edad)
        entrada_edad.focus()
        return

    if not acepta_var.get():
        messagebox.showwarning(
            "Términos y condiciones",
            "Debe aceptar los términos y condiciones para continuar.",
        )
        return

    resumen = (
        f"Nombre: {nombre_var.get().strip()} {apellido_var.get().strip()}\n"
        f"Edad: {resultado_edad}\n"
        f"Email: {email_var.get().strip()}\n"
        f"Curso: {curso_var.get().strip()}\n"
        f"Modalidad: {modalidad_var.get()}"
    )

    if messagebox.askyesno("Confirmar inscripción", f"¿Desea guardar este registro?\n\n{resumen}"):
        registro = {
            "nombre": nombre_var.get().strip(),
            "apellido": apellido_var.get().strip(),
            "edad": resultado_edad,
            "email": email_var.get().strip(),
            "curso": curso_var.get().strip(),
            "modalidad": modalidad_var.get(),
        }
        inscripciones.append(registro)
        messagebox.showinfo("Éxito", "Estudiante inscripto correctamente.")
        limpiar_campos(pedir_confirmacion=False)


def salir_aplicacion():
    if hay_datos_cargados():
        confirmar = messagebox.askyesno(
            "Salir",
            "Hay datos sin guardar en el formulario. ¿Desea salir de todas formas?",
        )
        if not confirmar:
            return
    app.destroy()


# Botones de acción
frame_botones = ttk.Frame(frame)
frame_botones.grid(row=8, column=0, columnspan=2, pady=20)

boton_guardar = ttk.Button(
    frame_botones,
    text="Guardar",
    command=guardar_inscripcion,
    bootstyle=SUCCESS,
    state=DISABLED,
    width=14,
)
boton_guardar.pack(side="left", padx=6)

boton_limpiar = ttk.Button(
    frame_botones,
    text="Limpiar",
    command=limpiar_campos,
    bootstyle=SECONDARY,
    width=14,
)
boton_limpiar.pack(side="left", padx=6)

boton_salir = ttk.Button(
    frame_botones,
    text="Salir",
    command=salir_aplicacion,
    bootstyle=DANGER,
    width=14,
)
boton_salir.pack(side="left", padx=6)

# Bindings de eventos
for entrada in (entrada_nombre, entrada_apellido, entrada_edad, entrada_email):
    entrada.bind("<KeyRelease>", actualizar_estado_guardar)
    entrada.bind("<FocusIn>", al_ganar_foco)
    entrada.bind("<FocusOut>", al_perder_foco)

combo_curso.bind("<<ComboboxSelected>>", actualizar_estado_guardar)
app.protocol("WM_DELETE_WINDOW", salir_aplicacion)

app.mainloop()