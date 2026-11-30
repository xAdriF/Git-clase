
import tkinter as tk

def saludar():
    nombre = entrada.get().strip()

    if nombre:
        resultado.config(text=f"¡Hola, {nombre}!")
    else:
        resultado.config(text="Introduce un nombre")

# Crear ventana
ventana = tk.Tk()
ventana.title("Mi aplicación")
ventana.geometry("400x350")
ventana.configure(bg="#f0f4f8")
ventana.resizable(False, False)

# Título
tk.Label(
    ventana,
    text="¡Bienvenido!",
    font=("Arial", 24, "bold"),
    bg="#f0f4f8",
    fg="#263449"
).pack(pady=25)

# Campo de texto
tk.Label(
    ventana,
    text="Introduce tu nombre",
    bg="#f0f4f8",
    font=("Arial", 12)
).pack()

entrada = tk.Entry(ventana, font=("Arial", 14), width=25)
entrada.pack(pady=10)

# Botón saludar
tk.Button(
    ventana,
    text="Saludar",
    command=saludar,
    bg="#2563eb",
    fg="white",
    font=("Arial", 12),
    width=20,
    cursor="hand2"
).pack(pady=10)

# Mostrar resultado
resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 14),
    bg="#f0f4f8"
)
resultado.pack(pady=10)

# Botón salir
tk.Button(
    ventana,
    text="Salir",
    command=ventana.destroy,
    bg="#dc2626",
    fg="white",
    width=15,
    cursor="hand2"
).pack(pady=10)

# Ejecutar aplicación
ventana.mainloop()
