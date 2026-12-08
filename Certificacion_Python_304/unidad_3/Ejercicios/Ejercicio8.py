"""Intentar eliminar un archivo y visa si el archivo no existe"""
import os
try:
    # Busca el archivo en la carpete de trabajo 
    # he intenta eliminaro
    os.remove("borrador.txt")
except FileExistsError:
    print("El archivo ya no existe")