import os
import sys
import subprocess
import tkinter as tk
from tkinter import messagebox

def ejecutar_archivo(nombre_archivo):
    #Obtiene la carpeta donde está guardado este archivo main.py
    ruta_carpeta_actual = os.path.dirname(os.path.abspath(__file__))
    #Une la carpeta actual con el nombre del archivo que se quiere abrir
    ruta_completa_archivo = os.path.join(ruta_carpeta_actual, nombre_archivo)

    #Verifica si el archivo realmente existe en la carpeta
    if os.path.exists(ruta_completa_archivo):
        try:
            #Captura el ejecutable de Python activo (el entorno virtual de PyCharm)
            python_ejecutable = sys.executable

            #Lanza el script como un subproceso aislado usando una lista de argumentos
            #Esto evita fallos si la ruta de la carpeta tiene espacios en blanco
            subprocess.Popen([python_ejecutable, ruta_completa_archivo])

        except Exception as e:
            #Muestra un mensaje si el sistema operativo bloquea la apertura del archivo
            messagebox.showerror("Error de Ejecución", f"No se pudo iniciar el proceso:\n{e}")
    else:
        #Alerta si el archivo no se llama exactamente igual o cambió de carpeta
        messagebox.showerror("Error de Ruta",
                             f"No se encontró el archivo:\n{nombre_archivo}\n\nAsegúrate de que se llama exactamente así en PyCharm.")

#Interfaz del menu principal
ventana_maestra = tk.Tk()
ventana_maestra.title("Laboratorio de Fundamentos Python - UBA")
ventana_maestra.geometry("650x500")
ventana_maestra.config(bg="#e0e0e0")

#Cabecera Fija Institucional
cabecera = tk.Frame(ventana_maestra, bg="#1E88E5", pady=15, padx=20)
cabecera.pack(fill="x")

lbl_titulo_lab = tk.Label(cabecera, text="Laboratorio de Fundamentos Python", font=("Arial", 16, "bold"), fg="white", bg="#1E88E5")
lbl_titulo_lab.pack(anchor="w")

lbl_autor = tk.Label(cabecera, text="Desarrollador: Angy Hidalgo  |  Fecha de Entrega: 25/06/2026", font=("Arial", 10), fg="#E3F2FD", bg="#1E88E5")
lbl_autor.pack(anchor="w", pady=(5, 0))

#Contenedor Central de Botones
contenedor = tk.Frame(ventana_maestra, bg="#f5f5f5", padx=20, pady=20)
contenedor.pack(fill="both", expand=True, padx=15, pady=15)

lbl_seleccione = tk.Label(contenedor, text="Seleccione el ejercicio que desea ejecutar:", font=("Arial", 12, "italic"), bg="#f5f5f5")
lbl_seleccione.pack(pady=15)

#Se usa 'lambda' para que las funciones no se ejecuten solas al abrir el programa, sino únicamente cuando el usuario hace clic en el botón.
btn_ej1 = tk.Button(contenedor, text="Ejercicio 1: Generador de QR ", width=45, font=("Arial", 10, "bold"),
                    bg="#3F51B5", fg="white", relief="flat",
                    command=lambda: ejecutar_archivo("ejercicio1.py"))
btn_ej1.pack(pady=8)

btn_ej2 = tk.Button(contenedor, text="Ejercicio 2: Lista de Contactos", width=45, font=("Arial", 10, "bold"),
                    bg="#3F51B5", fg="white", relief="flat",
                    command=lambda: ejecutar_archivo("ejercicio2.py"))
btn_ej2.pack(pady=8)

btn_ej3 = tk.Button(contenedor, text="Ejercicio 3: Juego de Colores", width=45, font=("Arial", 10, "bold"),
                    bg="#3F51B5", fg="white", relief="flat",
                    command=lambda: ejecutar_archivo("ejercicio3.py"))
btn_ej3.pack(pady=8)

btn_ej4 = tk.Button(contenedor, text="Ejercicio 4: Administrador de Tareas (To-Do List)", width=45, font=("Arial", 10, "bold"),
                    bg="#3F51B5", fg="white", relief="flat",
                    command=lambda: ejecutar_archivo("ejercicio4.py"))
btn_ej4.pack(pady=8)

btn_ej5 = tk.Button(contenedor, text="Ejercicio 5: Organizador de Imágenes (Por consola)", width=45, font=("Arial", 10, "bold"),
                    bg="#009688", fg="white", relief="flat",
                    command=lambda: ejecutar_archivo("ejercicio_imagenes.py"))
btn_ej5.pack(pady=8)

#Mantiene la ventana abierta y escuchando las interacciones del usuario
ventana_maestra.mainloop()