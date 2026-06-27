import os
from PIL import Image

# Busca la carpeta "Prueba-Imagenes" dentro del directorio del proyecto de forma automática
ruta_proyecto = os.path.dirname(os.path.abspath(__file__))
RUTA = os.path.join(ruta_proyecto, "Prueba-Imagenes")

print("Midiendo las imágenes de la carpeta...")
print("--------------------------------------")

#Recorre de forma lineal todos los nombres de archivos presentes en el directorio raíz
for nombre in os.listdir(RUTA):
    #Concatena la dirección base con el nombre del elemento para obtener su ruta absoluta
    ruta_de_la_foto = os.path.join(RUTA, nombre)
    try:
        #Abre la imagen usando un administrador de contexto para liberar la memoria RAM al terminar
        with Image.open(ruta_de_la_foto) as img:
            #Desempaqueta la tupla .size en dos variables independientes: ancho y alto
            ancho, alto = img.size

            #Clasificación condicional estricta basada en la resolución horizontal (píxeles)
            if ancho < 1024:
                nombre_subcarpeta = "Pequeñas"
            elif ancho <= 1920:
                nombre_subcarpeta = "Medianas"
            else:
                nombre_subcarpeta = "Grandes"

            #Ensambla la ruta de la subcarpeta correspondiente (Pequeñas / Medianas / Grandes)
            ruta_nueva_carpeta = os.path.join(RUTA, nombre_subcarpeta)
            #Crea el subdirectorio en disco de forma segura; si ya existe, no hace nada
            os.makedirs(ruta_nueva_carpeta, exist_ok=True)
            #Define la ubicación final combinando la subcarpeta con el nombre original del archivo
            ruta_destino_final = os.path.join(ruta_nueva_carpeta, nombre)
            #Mueve físicamente el archivo desde la raíz hacia su nueva carpeta asignada
            os.rename(ruta_de_la_foto, ruta_destino_final)
            #Imprime el log de éxito con los metadatos procesados en la terminal
            print(f"✔ Moviendo [{nombre}] ({ancho}x{alto}px) Carpeta: {nombre_subcarpeta}")

    except Exception as e:
        #Captura defensiva en silencio: si no es una imagen o está corrupta, salta al siguiente archivo
        pass

print("--------------------------------------")
print("¡Clasificación terminada con éxito! Revisa tu carpeta en Windows.")