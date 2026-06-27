import tkinter as tk
from tkinter import messagebox

#Lista global en memoria RAM para gestionar el orden lógico de las tareas
lista_tareas = []

def agregar_tarea():
    # Obtiene el texto y remueve los espacios en blanco de los extremos
    tarea = entrada_tarea.get().strip()
    #Valida que el campo no esté vacío
    if not tarea:
        messagebox.showerror("Error", "No ingresado para agregar tarea.")
        return
    #Agrega el registro al backend (lista) y lo inserta al final del componente visual
    lista_tareas.append(tarea)
    lista_visual.insert(tk.END, tarea)
    #Borra el contenido de la caja de texto para permitir una nueva entrada
    entrada_tarea.delete(0, tk.END)


def marcar_completada():
    # Captura la tupla con el índice de la tarea seleccionada por el usuario
    seleccion = lista_visual.curselection()
    if not seleccion:
        messagebox.showwarning("Advertencia", "Por favor, selecciona una tarea de la lista.")
        return
    indice = seleccion[0]
    tarea_actual = lista_tareas[indice]
    #Si la tarea no ha sido completada, le concatena el símbolo de verificación
    if not tarea_actual.startswith("✔"):
        tarea_marcada = f"✔ {tarea_actual}"
        #Actualiza el backend y refresca la celda borrando e insertando en la misma posición
        lista_tareas[indice] = tarea_marcada
        lista_visual.delete(indice)
        lista_visual.insert(indice, tarea_marcada)


def eliminar_tarea():
    #Captura el índice del elemento seleccionado
    seleccion = lista_visual.curselection()
    if not seleccion:
        messagebox.showwarning("Advertencia", "Por favor, selecciona una tarea de la lista.")
        return
    indice = seleccion[0]
    #Remueve la tarea tanto de la lista lógica (RAM) como del Listbox visual
    lista_tareas.pop(indice)
    lista_visual.delete(indice)


def guardar_tareas():
    #Abre o crea el archivo físico aplicando codificación UTF-8 para evitar caracteres rotos
    with open("tareas.txt", "w", encoding="utf-8") as archivo:
        for tarea in lista_tareas:
            # Escribe cada elemento agregando de forma explícita el salto de línea
            archivo.write(f"{tarea}\n")
    messagebox.showinfo("Guardado", "Tareas guardadas con éxito.")


def cargar_tareas():
    #Vacía las estructuras lógicas y visuales para evitar duplicaciones al recargar
    lista_tareas.clear()
    lista_visual.delete(0, "end")

    try:
        #Intenta abrir el archivo de texto en modo lectura
        with open("tareas.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                tarea = linea.strip()
                #Descarta líneas vacías y repobla el backend y la vista
                if tarea:
                    lista_tareas.append(tarea)
                    lista_visual.insert(tk.END, tarea)
    except FileNotFoundError:
        #Control defensivo pacífico si es la primera vez que se ejecuta la app y no hay archivo
        messagebox.showinfo("Info", "No se encontró ningún archivo de tareas guardadas.")


ventana = tk.Tk()
ventana.title("Ejercicio 4 - Administrador de Tareas")
ventana.geometry("640x550")
ventana.config(bg="#e0e0e0", pady=15, padx=15)

#Tarjeta Blanca Central
tarjeta = tk.Frame(ventana, bg="#f5f5f5", padx=25, pady=25, bd=1, relief="groove")
tarjeta.grid(row=0, column=0, sticky="nsew")

#Pesos del contenedor principal para estirar la tarjeta central de forma responsiva
ventana.grid_rowconfigure(0, weight=1)
ventana.grid_columnconfigure(0, weight=1)

#Fila 0: Título principal
titulo = tk.Label(tarjeta, text="Lista de Tareas Pendientes", font=("Arial", 14, "bold"), bg="#f5f5f5", fg="#1E88E5")
titulo.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 15))

# Fila 1: Etiqueta guía del formulario
tk.Label(tarjeta, text="Nueva Tarea:", font=("Arial", 10, "bold"), bg="#f5f5f5", fg="#424242").grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 4))

#Fila 2: Caja de entrada de texto y Botón de adición lateral
entrada_tarea = tk.Entry(tarjeta, font=("Arial", 11), bd=1, relief="solid")
entrada_tarea.grid(row=2, column=0, columnspan=2, sticky="we", ipady=4, padx=(0, 10))

boton_agregar = tk.Button(tarjeta, text="Agregar Tarea", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                          relief="flat", command=agregar_tarea)
boton_agregar.grid(row=2, column=2, sticky="we", ipady=2)

#Fila 3: Listbox principal (ocupa columnas 0 y 1)
lista_visual = tk.Listbox(tarjeta, font=("Arial", 11), bd=1, relief="solid", selectbackground="#b2dfdb",
                          selectforeground="black")
lista_visual.grid(row=3, column=0, columnspan=2, sticky="nsew", padx=(0, 15), pady=15)

#Sub-marco lateral derecho en la Columna 2 para los botones de gestión interna
frame_acciones = tk.Frame(tarjeta, bg="#f5f5f5")
frame_acciones.grid(row=3, column=2, sticky="nw", pady=15)

boton_completar = tk.Button(frame_acciones, text="Marcar Hecho", bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                            width=18,
                            relief="flat", height=2, command=marcar_completada)
boton_completar.grid(row=0, column=0, pady=(0, 10), sticky="we")

boton_eliminar = tk.Button(frame_acciones, text="Eliminar Tarea", bg="#F44336", fg="white", font=("Arial", 10, "bold"),
                           width=18,
                           relief="flat", height=2, command=eliminar_tarea)
boton_eliminar.grid(row=1, column=0, pady=10, sticky="we")

# Fila 4: Línea divisoria decorativa sutil
separador = tk.Frame(tarjeta, bg="#e0e0e0", height=1)
separador.grid(row=4, column=0, columnspan=3, sticky="we", pady=15)

#Fila 5: Botones inferiores de persistencia y manejo de archivos (.txt)
boton_guardar = tk.Button(tarjeta, text="Guardar en Archivo", bg="#607D8B", fg="white", font=("Arial", 10, "bold"),
                          relief="flat", height=2, command=guardar_tareas)
boton_guardar.grid(row=5, column=0, sticky="we", padx=(0, 5))

boton_cargar = tk.Button(tarjeta, text="Cargar desde Archivo", bg="#FF9800", fg="white", font=("Arial", 10, "bold"),
                         relief="flat", height=2, command=cargar_tareas)
boton_cargar.grid(row=5, column=1, columnspan=2, sticky="we", padx=(5, 0))

#Configuración de proporciones: el Listbox se expande al máximo; la botonera lateral queda fija
tarjeta.grid_columnconfigure(0, weight=1)
tarjeta.grid_columnconfigure(1, weight=1)
tarjeta.grid_columnconfigure(2, weight=0)
tarjeta.grid_rowconfigure(3, weight=1)  # Obliga al Listbox a estirarse verticalmente

ventana.mainloop()