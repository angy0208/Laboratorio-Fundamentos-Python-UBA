import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import qrcode
from PIL import ImageTk

#Variable global para retener la imagen en memoria y permitir su descarga posterior
imagen_qr_global = None


def generar_qr():
    global imagen_qr_global

    #Obtiene y convierte los parámetros seleccionados en la interfaz
    tamano = int(opcion_tamano.get())
    color_qr = opcion_color.get()
    color_fondo = opcion_fondo.get()

    #Valida que el código y el fondo no tengan el mismo color
    if color_qr == color_fondo:
        messagebox.showerror("Error de Diseño", "El color del QR y el fondo no pueden ser iguales.")
        return

    #URL estática de destino para el código QR
    url = "https://www.python.org"

    #Inicializa el motor de qrcode y calcula la distribución óptima
    qr = qrcode.QRCode(version=1, box_size=tamano, border=4)
    qr.add_data(url)
    qr.make(fit=True)

    #Renderiza la imagen binaria combinando los colores seleccionados
    imagen_qr_global = qr.make_image(fill_color=color_qr, back_color=color_fondo)

    #Transforma la imagen a un formato compatible con Tkinter y la muestra en pantalla
    img_tk = ImageTk.PhotoImage(imagen_qr_global)
    label_imagen.config(image=img_tk, bg="white")
    label_imagen.image = img_tk  # Mantiene la referencia para evitar que Python la borre de la memoria


def descargar_qr():
    # Valida que exista un QR generado antes de intentar guardar
    if imagen_qr_global is None:
        messagebox.showwarning("Advertencia", "Primero debes generar un código QR para poder descargarlo.")
        return

    #Abre el explorador de archivos nativo de Windows para elegir la ruta de guardado
    ruta_archivo = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("Imagen PNG", "*.png")],
        title="Guardar Código QR"
    )

    #Si el usuario no cancela el diálogo, guarda la imagen físicamente en el disco
    if ruta_archivo:
        imagen_qr_global.save(ruta_archivo)
        messagebox.showinfo("Éxito", "¡Código QR descargado y guardado correctamente!")


ventana = tk.Tk()
ventana.title("Ejercicio 2 - Generador QR")
ventana.geometry("520x640")
ventana.config(bg="#e0e0e0", pady=15, padx=15)

#Distribución del grid principal para centrar la tarjeta
ventana.rowconfigure(0, weight=1)
ventana.columnconfigure(0, weight=1)

#Tarjeta Blanca Central
tarjeta = tk.Frame(ventana, bg="#f5f5f5", padx=25, pady=25, bd=1, relief="groove")
tarjeta.grid(row=0, column=0, sticky="nsew")

#Pesos internos para que el área del visor sea la que se estire al agrandar la ventana
tarjeta.columnconfigure(0, weight=1)
tarjeta.rowconfigure(2, weight=1)

titulo = tk.Label(tarjeta, text="Generador de Códigos QR", font=("Arial", 14, "bold"), bg="#f5f5f5", fg="#1E88E5")
titulo.grid(row=0, column=0, sticky="w", pady=(0, 20))

#Contenedor de configuracion
frame_config = tk.Frame(tarjeta, bg="#f5f5f5")
frame_config.grid(row=1, column=0, sticky="ew", pady=(0, 15))

#Divide el marco en 3 columnas simétricas de tamaño idéntico
frame_config.columnconfigure((0, 1, 2), weight=1, uniform="columnas_config")

#Desplegable: Píxeles (Tamaño)
f_tam = tk.Frame(frame_config, bg="#f5f5f5")
f_tam.grid(row=0, column=0, sticky="ew", padx=4)
f_tam.columnconfigure(0, weight=1)

tk.Label(f_tam, text="Píxeles", font=("Arial", 9, "bold"), bg="#f5f5f5", fg="#616161").grid(row=0, column=0, sticky="w")
opciones_tamano = ["5", "8", "10", "12", "15"]
opcion_tamano = tk.StringVar(ventana)
opcion_tamano.set(opciones_tamano[2])
menu_tamano = tk.OptionMenu(f_tam, opcion_tamano, *opciones_tamano)
menu_tamano.config(bg="white", font=("Arial", 10), relief="solid", bd=1, highlightthickness=0)
menu_tamano.grid(row=1, column=0, sticky="ew", pady=4)

#Desplegable: Color QR
f_col = tk.Frame(frame_config, bg="#f5f5f5")
f_col.grid(row=0, column=1, sticky="ew", padx=4)
f_col.columnconfigure(0, weight=1)

tk.Label(f_col, text="Color QR", font=("Arial", 9, "bold"), bg="#f5f5f5", fg="#616161").grid(row=0, column=0, sticky="w")
opciones_colores = ["black", "blue", "red", "green", "purple"]
opcion_color = tk.StringVar(ventana)
opcion_color.set(opciones_colores[0])
menu_color = tk.OptionMenu(f_col, opcion_color, *opciones_colores)
menu_color.config(bg="white", font=("Arial", 10), relief="solid", bd=1, highlightthickness=0)
menu_color.grid(row=1, column=0, sticky="ew", pady=4)

#Desplegable: Color Fondo
f_fon = tk.Frame(frame_config, bg="#f5f5f5")
f_fon.grid(row=0, column=2, sticky="ew", padx=4)
f_fon.columnconfigure(0, weight=1)

tk.Label(f_fon, text="Fondo", font=("Arial", 9, "bold"), bg="#f5f5f5", fg="#616161").grid(row=0, column=0, sticky="w")
opciones_fondos = ["white", "yellow", "lightgray", "cyan"]
opcion_fondo = tk.StringVar(ventana)
opcion_fondo.set(opciones_fondos[0])
menu_fondo = tk.OptionMenu(f_fon, opcion_fondo, *opciones_fondos)
menu_fondo.config(bg="white", font=("Arial", 10), relief="solid", bd=1, highlightthickness=0)
menu_fondo.grid(row=1, column=0, sticky="ew", pady=4)


#Marco del qr
marco_visor = tk.Frame(tarjeta, bg="white", bd=1, relief="solid", height=260)
marco_visor.grid(row=2, column=0, sticky="nsew", pady=15)

marco_visor.rowconfigure(0, weight=1)
marco_visor.columnconfigure(0, weight=1)
# Evita que el contenedor colapse o se deforme al recibir imágenes de distintos tamaños
marco_visor.grid_propagate(False)

label_imagen = tk.Label(marco_visor, bg="white")
label_imagen.grid(row=0, column=0, sticky="nsew")


#Botones de acciones inferiores
frame_botones = tk.Frame(tarjeta, bg="#f5f5f5")
frame_botones.grid(row=3, column=0, sticky="ew", pady=(10, 0))

#Distribuye los dos botones inferiores al 50% de ancho exacto cada uno
frame_botones.columnconfigure((0, 1), weight=1, uniform="botones")

btn_generar = tk.Button(frame_botones, text="Generar Código QR", bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                          relief="flat", height=2, command=generar_qr)
btn_generar.grid(row=0, column=0, sticky="ew", padx=(0, 5))

btn_descargar = tk.Button(frame_botones, text="Descargar Archivo", bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                            relief="flat", height=2, command=descargar_qr)
btn_descargar.grid(row=0, column=1, sticky="ew", padx=(5, 0))

ventana.mainloop()