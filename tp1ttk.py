import ttkbootstrap as ttk
from ttkbootstrap.constants import DANGER, INFO, PRIMARY, SUCCESS


def procesar_ficha():
    nombre = entrada_nombre.get().strip()
    apellido = entrada_apellido.get().strip()
    edad = entrada_edad.get().strip()
    curso = entrada_curso.get().strip()

    if not nombre or not apellido or not edad or not curso:
        etiqueta_estado.configure(
            text="Complete todos los campos obligatorios.",
            bootstyle=DANGER,
        )
        etiqueta_resultado.configure(text="")
        return

    etiqueta_estado.configure(
        text="Ficha procesada correctamente.",
        bootstyle=SUCCESS,
    )
    etiqueta_resultado.configure(
        text=f"Estudiante: {nombre} {apellido}\nEdad: {edad} años\nCurso: {curso}",
        bootstyle=INFO,
    )


ventana = ttk.Window(title="Ficha del estudiante", themename="flatly")
ventana.geometry("500x400")

ttk.Label(
    ventana,
    text="FICHA DEL ESTUDIANTE",
    font=("Arial", 16, "bold"),
    bootstyle=PRIMARY,
).pack(pady=(15, 10))

ttk.Label(ventana, text="Nombre:").pack(pady=(5, 2))
entrada_nombre = ttk.Entry(ventana, width=35)
entrada_nombre.pack(pady=(0, 8))

ttk.Label(ventana, text="Apellido:").pack(pady=(5, 2))
entrada_apellido = ttk.Entry(ventana, width=35)
entrada_apellido.pack(pady=(0, 8))

ttk.Label(ventana, text="Edad:").pack(pady=(5, 2))
entrada_edad = ttk.Entry(ventana, width=35)
entrada_edad.pack(pady=(0, 8))

ttk.Label(ventana, text="Curso / Carrera:").pack(pady=(5, 2))
entrada_curso = ttk.Entry(ventana, width=35)
entrada_curso.pack(pady=(0, 12))

ttk.Button(
    ventana,
    text="Procesar ficha",
    command=procesar_ficha,
    bootstyle=SUCCESS,
).pack(pady=8)

etiqueta_estado = ttk.Label(ventana, text="", font=("Arial", 10, "bold"))
etiqueta_estado.pack(pady=(5, 2))

etiqueta_resultado = ttk.Label(ventana, text="", justify="center")
etiqueta_resultado.pack(pady=5)

ventana.mainloop()