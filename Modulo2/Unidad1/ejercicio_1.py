"""
Ejercicio 1 (M2-U1)
Realizar una app con Tkinter que presente dos botones:
- El primero (Alta) toma los valores de los campos de entrada y los imprime en consola.
- El segundo (Sorpresa) cambia el color de fondo de la aplicacion.
"""

import random
import tkinter as tk

# Toma los valores de los tres campos y los imprime en consola
def alta(entry_titulo, entry_ruta, entry_descripcion):
    titulo = entry_titulo.get()
    ruta = entry_ruta.get()
    descripcion = entry_descripcion.get()
    print("Nueva alta de datos")
    print(titulo, ruta, descripcion)

# Cambia el color de fondo de la ventana por uno elegido al azar
def cambiar_color(ventana):
    colores = ["lightblue", "lightgreen", "khaki", "salmon", "lavender"]
    ventana.config(bg=random.choice(colores))

# Crea la ventana principal y le pone titulo
ventana = tk.Tk()
ventana.title("Tarea POO")

# Crea el encabezado y lo ubica ocupando las dos columnas
tk.Label(ventana, text="Ingrese sus datos").grid(row=0, column=0, pady=10, columnspan=2)

# Crea la etiqueta y el campo de entrada de la ruta
tk.Label(ventana, text="Titulo").grid(row=1, column=0)
entry_titulo = tk.Entry(ventana)
entry_titulo.grid(row=1, column=1, padx=10)

# Crea la etiqueta y el campo de entrada de la ruta
tk.Label(ventana, text="Ruta").grid(row=2, column=0)
entry_ruta = tk.Entry(ventana)
entry_ruta.grid(row=2, column=1, padx=10)

# Crea la etiqueta y el campo de entrada de la descripcion
tk.Label(ventana, text="Descripcion").grid(row=3, column=0)
entry_descripcion = tk.Entry(ventana)
entry_descripcion.grid(row=3, column=1, padx=10)

# Crea el boton de alta
boton_alta = tk.Button(
    ventana,
    text="Alta",
    command=lambda: alta(entry_titulo, entry_ruta, entry_descripcion),
)
boton_alta.grid(row=4, column=0)

# Crea el boton sorpresa
boton_sorpresa = tk.Button(
    ventana,
    text="Sorpresa",
    command=lambda: cambiar_color(ventana),
)
boton_sorpresa.grid(row=4, column=1)

# Inicia el bucle principal que mantiene la ventana abierta
ventana.mainloop()

