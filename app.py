from PIL import Image

# Carga tu imagen original (asegúrate de poner el nombre exacto de tu archivo)
imagen = Image.open("logo_balas.png")

# La redimensiona a 512x512
imagen_redimensionada = imagen.resize((512, 512))

# Guarda el nuevo icono listo para WebIntoApp
imagen_redimensionada.save("icono_512.png")
print("¡Icono generado con éxito!")
