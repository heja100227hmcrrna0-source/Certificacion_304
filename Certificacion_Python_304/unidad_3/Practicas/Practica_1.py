def crear_archivo():
    nombre=input("Escribe tu nombre: ")
    grupo=input("Escribe tu grupo: ")
    promedio=input("Escribe tu promedio: ")
    try:
        with open ("datos.txt", "x", encoding="utf-8") as archivo:
            archivo.write(nombre + "," + grupo + "," + promedio + "\n")
            print("Archivo creado")
    except FileExistsError:
            print("El archivo no existe")
def leer_archivo():
        with open ("datos.txt", "r", encoding="utf-8") as archivo:
            resto = archivo.read()
            print("Texto restante:", repr(resto))
            print("Lectura al final: ", repr(archivo.readline()))
            archivo.seek(0)
            for linea in archivo:
                print(linea.rstrip("\n"))
print("1.Crear archivo")
print("2.Leer archivo")
opcion=int(input("Introduce tu opcion (1/2)"))
if opcion !=(1,2):
     print("Numero fuera del rango de 1 y 2")
elif opcion==1:
    crear_archivo()
else:
    leer_archivo()

