import tkinter as tk
from tkinter import messagebox
from tkinter import ttk  # Necesario para usar el Treeview (Tablas)

agenda = {}

def agregar_contacto():
    nombre = nombre_contacto.get()
    telefono = telefono_contacto.get().strip()
    #Valida que ninguno de los dos campos de entrada esté vacío
    if not nombre or not telefono:
        messagebox.showwarning("Campos Vacíos", "Por favor, llena ambos campos.")
        return
    #Verifica si el número telefónico ya existe como clave única en el diccionario
    if telefono in agenda:
        messagebox.showinfo("Info", "Contacto existente")
        return
    #Guarda el registro en el diccionario e inyecta la nueva fila en la tabla visual
    agenda[telefono] = nombre
    tabla.insert("", tk.END, values=(nombre, telefono))
    #Limpia las cajas de texto de entrada
    nombre_contacto.delete(0, tk.END)
    telefono_contacto.delete(0, tk.END)
    messagebox.showinfo("Éxito", "Contacto agregado correctamente.")


def buscar_contacto():
    busqueda = telefono_buscar.get().strip()
    #Valida que se haya escrito un criterio de búsqueda
    if not busqueda:
        messagebox.showwarning("Campo Vacío", "Por favor, escriba el numero.")
        return
    #Limpia todas las filas visuales actuales de la tabla antes de mostrar el resultado
    for fila in tabla.get_children():
        tabla.delete(fila)
    #Si la clave existe en el diccionario, recupera el nombre e inserta la coincidencia
    if busqueda in agenda:
        nombre = agenda[busqueda]
        tabla.insert("", tk.END, values=(nombre, busqueda))
    else:
        messagebox.showinfo("No encontrado", "No existe ningún contacto con ese número de teléfono.")


def mostrar_todo():
    # Vacía por completo la tabla visual para evitar duplicar registros en pantalla
    for fila in tabla.get_children():
        tabla.delete(fila)
    #Valida si el diccionario estructural no contiene datos
    if not agenda:
        messagebox.showinfo("Agenda Vacía", "No hay contactos guardados en la agenda.")
        return
    #Recorre todos los pares clave-valor del diccionario y los repobla en la tabla
    for telefono, nombre in agenda.items():
        tabla.insert("", tk.END, values=(nombre, telefono))

ventana = tk.Tk()
ventana.title("Ejercicio 2 - Lista de Contactos")
ventana.geometry("840x600")
ventana.config(bg="#e0e0e0", pady=15, padx=15)

#  del grid de la ventana principal
ventana.rowconfigure(0, weight=1)
ventana.columnconfigure(0, weight=1)

#Configuración de estilos modernos para elementos ttk (Treeview)
estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Treeview.Heading", font=("Arial", 10, "bold"), background="#1E88E5", foreground="white", relief="flat")
estilo.configure("Treeview", font=("Arial", 10), rowheight=25, fieldbackground="white", relief="solid", bd=1)
estilo.map("Treeview.Heading", background=[('active', '#1565C0')]) # Color al pasar el mouse por la cabecera

#Tarjeta Blanca Central
tarjeta = tk.Frame(ventana, bg="#f5f5f5", padx=25, pady=25, bd=1, relief="groove")
tarjeta.grid(row=0, column=0, sticky="nsew")

#Configuración del grid de la tarjeta
tarjeta.columnconfigure(0, weight=1)
tarjeta.rowconfigure(4, weight=1)  # La fila 4 (donde se aloja la tabla) se expandirá verticalmente

#Título de la sección
titulo = tk.Label(tarjeta, text="Agenda Digital de Contactos", font=("Arial", 14, "bold"), bg="#f5f5f5", fg="#1E88E5")
titulo.grid(row=0, column=0, sticky="w", pady=(0, 20))

#Panel superior de acciones
panel_superior = tk.Frame(tarjeta, bg="#f5f5f5")
panel_superior.grid(row=1, column=0, sticky="ew", pady=(0, 15))

#Dividir el panel superior en dos columnas simétricas
panel_superior.columnconfigure((0, 1), weight=1, uniform="columnas_paneles")

#Columna Izquierda: Agregar Contacto
frame_agregar = tk.LabelFrame(panel_superior, text=" Añadir Nuevo Contacto ", font=("Arial", 10, "bold"), bg="#f5f5f5", fg="#424242", padx=15, pady=10)
frame_agregar.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
frame_agregar.columnconfigure(0, weight=1)

tk.Label(frame_agregar, text="Nombre completo:", font=("Arial", 9), bg="#f5f5f5", fg="#616161").grid(row=0, column=0, sticky="w", pady=(2, 2))
nombre_contacto = tk.Entry(frame_agregar, font=("Arial", 10), bd=1, relief="solid")
nombre_contacto.grid(row=1, column=0, sticky="ew", pady=(0, 8))

tk.Label(frame_agregar, text="Número telefónico:", font=("Arial", 9), bg="#f5f5f5", fg="#616161").grid(row=2, column=0, sticky="w", pady=(2, 2))
telefono_contacto = tk.Entry(frame_agregar, font=("Arial", 10), bd=1, relief="solid")
telefono_contacto.grid(row=3, column=0, sticky="ew", pady=(0, 12))

boton_agregar = tk.Button(frame_agregar, text="+ Registrar Contacto", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                          relief="flat", height=1, command=agregar_contacto)
boton_agregar.grid(row=4, column=0, sticky="ew")

#Columna Derecha: Búsqueda y Filtros
frame_operaciones = tk.LabelFrame(panel_superior, text=" Consultas y Filtros ", font=("Arial", 10, "bold"), bg="#f5f5f5", fg="#424242", padx=15, pady=10)
frame_operaciones.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
frame_operaciones.columnconfigure(0, weight=1)

tk.Label(frame_operaciones, text="Buscar por teléfono:", font=("Arial", 9), bg="#f5f5f5", fg="#616161").grid(row=0, column=0, sticky="w", pady=(2, 2))
telefono_buscar = tk.Entry(frame_operaciones, font=("Arial", 10), bd=1, relief="solid")
telefono_buscar.grid(row=1, column=0, sticky="ew", pady=(0, 12))

#Botonera de consulta horizontal
frame_btn_busqueda = tk.Frame(frame_operaciones, bg="#f5f5f5")
frame_btn_busqueda.grid(row=2, column=0, sticky="ew", pady=(10, 0))
frame_btn_busqueda.columnconfigure((0, 1), weight=1, uniform="botones_busqueda")

boton_buscar = tk.Button(frame_btn_busqueda, text="Buscar", bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                         relief="flat", command=buscar_contacto)
boton_buscar.grid(row=0, column=0, sticky="ew", padx=(0, 5))

boton_mostrar = tk.Button(frame_btn_busqueda, text="Ver Todos", bg="#FF9800", fg="white", font=("Arial", 10, "bold"),
                          command=mostrar_todo)
boton_mostrar.grid(row=0, column=1, sticky="ew", padx=(5, 0))


#Tabla Treeview
tk.Label(tarjeta, text="Registros Almacenados:", font=("Arial", 10, "bold"), bg="#f5f5f5", fg="#424242").grid(row=2, column=0, sticky="w", pady=(10, 5))

#Contenedor para la tabla
frame_tabla = tk.Frame(tarjeta, bg="white")
frame_tabla.grid(row=4, column=0, sticky="nsew")
frame_tabla.rowconfigure(0, weight=1)
frame_tabla.columnconfigure(0, weight=1)

tabla = ttk.Treeview(frame_tabla, columns=("Nombre", "Teléfono"), show="headings", height=8)

#Definimos los títulos de las cabeceras
tabla.heading("Nombre", text="Nombre del Contacto")
tabla.heading("Teléfono", text="Número de Teléfono")

#Ajustamos el ancho y centrado de las columnas
tabla.column("Nombre", width=370, anchor="w")
tabla.column("Teléfono", width=370, anchor="center")

tabla.grid(row=0, column=0, sticky="nsew")

ventana.mainloop()