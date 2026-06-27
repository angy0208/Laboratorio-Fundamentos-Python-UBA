import tkinter as tk
from tkinter import messagebox
import random

# Variables globales para definir el universo de opciones y almacenar la respuesta activa
colores = ["Rojo", "Amarillo", "Naranja", "Azul", "Verde", "Morado"]
color_secreto = ""

def iniciar_juego():
    global color_secreto
    #Selecciona un color pseudoaleatorio de la lista para inicializar el estado del juego
    color_secreto = random.choice(colores)
    #Restablece el texto instructivo de las pistas en la interfaz visual
    label_pista.config(text="Pista: ¡Haz tu primer intento!", fg="#757575")

def verificar_color(color_elegido):
    #Subconjuntos estructurados para clasificar la temperatura cromática de las opciones
    calidos = ["Rojo", "Amarillo", "Naranja"]
    frios = ["Azul", "Verde", "Morado"]

    #Evaluación de coincidencia exacta (Condición de victoria)
    if color_elegido == color_secreto:
        messagebox.showinfo("Ganaste", "¡Felicidades! Has adivinado el color secreto.")
        label_pista.config(text="¡Ganaste! ¡Felicidades!", fg="#4CAF50")
    else:
        #Lógica condicional anidada para determinar la desviación térmica del intento
        if color_secreto in calidos and color_elegido in frios:
            label_pista.config(text="Pista: Intenta con un color más cálido")
        elif color_secreto in frios and color_elegido in calidos:
            label_pista.config(text="Pista: Intenta con un color más frío!")
        else:
            #Si pertenecen al mismo subconjunto, deduce vecindad cromática por descarte
            label_pista.config(text="Pista: Estás muy cerca. Es otro color de la misma temperatura")

ventana = tk.Tk()
ventana.title("Ejercicio 3 - Juego de Colores")
ventana.geometry("560x520")
ventana.config(bg="#e0e0e0", pady=15, padx=15)

#Tarjeta Blanca Central
tarjeta = tk.Frame(ventana, bg="#f5f5f5", padx=25, pady=25, bd=1, relief="groove")
tarjeta.grid(row=0, column=0, sticky="nsew")

#Distribución del grid principal para habilitar la elasticidad del marco central
ventana.grid_rowconfigure(0, weight=1)
ventana.grid_columnconfigure(0, weight=1)

#Fila 0: Título de la aplicación
titulo = tk.Label(tarjeta, text="Adivina el Color Secreto", font=("Arial", 14, "bold"), bg="#f5f5f5", fg="#1E88E5")
titulo.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 15))

#Fila 1: Instrucciones de uso
instrucciones = tk.Label(tarjeta, text="He pensado un color de la lista... ¿Podrás adivinarlo?", font=("Arial", 11),
                         bg="#f5f5f5", fg="#424242")
instrucciones.grid(row=1, column=0, columnspan=3, sticky="w", pady=(0, 15))

#Fila 2 y 3: Paleta de Colores (Matriz simétrica de 2x3)
#Cada botón se posiciona por coordenadas y usa 'lambda' para transferir su color sin ejecutarse solo
btn_rojo = tk.Button(tarjeta, text="Rojo", bg="#E53935", fg="white", font=("Arial", 10, "bold"), width=14, height=2,
                     relief="flat", command=lambda: verificar_color("Rojo"))
btn_rojo.grid(row=2, column=0, padx=5, pady=5, sticky="we")

btn_amarillo = tk.Button(tarjeta, text="Amarillo", bg="#FDD835", fg="black", font=("Arial", 10, "bold"), width=14,
                         height=2,
                         relief="flat", command=lambda: verificar_color("Amarillo"))
btn_amarillo.grid(row=2, column=1, padx=5, pady=5, sticky="we")

btn_naranja = tk.Button(tarjeta, text="Naranja", bg="#FB8C00", fg="white", font=("Arial", 10, "bold"), width=14,
                        height=2,
                        relief="flat", command=lambda: verificar_color("Naranja"))
btn_naranja.grid(row=2, column=2, padx=5, pady=5, sticky="we")

btn_azul = tk.Button(tarjeta, text="Azul", bg="#1E88E5", fg="white", font=("Arial", 10, "bold"), width=14, height=2,
                     relief="flat", command=lambda: verificar_color("Azul"))
btn_azul.grid(row=3, column=0, padx=5, pady=5, sticky="we")

btn_verde = tk.Button(tarjeta, text="Verde", bg="#43A047", fg="white", font=("Arial", 10, "bold"), width=14, height=2,
                      relief="flat", command=lambda: verificar_color("Verde"))
btn_verde.grid(row=3, column=1, padx=5, pady=5, sticky="we")

btn_morado = tk.Button(tarjeta, text="Morado", bg="#8E24AA", fg="white", font=("Arial", 10, "bold"), width=14, height=2,
                       relief="flat", command=lambda: verificar_color("Morado"))
btn_morado.grid(row=3, column=2, padx=5, pady=5, sticky="we")

#Fila 4: Sub-marco aislado para contener el visor dinámico de pistas
marco_pista = tk.Frame(tarjeta, bg="white", bd=1, relief="solid")
marco_pista.grid(row=4, column=0, columnspan=3, pady=20, ipady=12, sticky="we")

label_pista = tk.Label(marco_pista, text="Pista: ¡Haz tu primer intento!", font=("Arial", 11, "bold", "italic"),
                       bg="white", fg="#757575")
label_pista.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
marco_pista.grid_columnconfigure(0, weight=1)

#Fila 5: Botón de control para reiniciar el estado de memoria del juego
btn_reiniciar = tk.Button(tarjeta, text="Reiniciar / Nuevo Color", bg="#757575", fg="white", font=("Arial", 10, "bold"),
                          relief="flat", height=2, command=iniciar_juego)
btn_reiniciar.grid(row=5, column=0, columnspan=3, sticky="we", pady=(10, 0))

#Configura proporciones idénticas (33.3% cada una) para forzar la simetría horizontal de los botones
tarjeta.grid_columnconfigure(0, weight=1)
tarjeta.grid_columnconfigure(1, weight=1)
tarjeta.grid_columnconfigure(2, weight=1)

#Invoca la función inicial para definir el primer color secreto antes de renderizar la ventana
iniciar_juego()
ventana.mainloop()