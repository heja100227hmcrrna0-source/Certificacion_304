"""ANGEL GABRIEL HARNÁNDEZ JARAMILLO"""
def convertir_metros(texto):

    try:
        cm = float(texto)

    except ValueError:
        print("Dato inválido")

    else:
        print(cm / 100)


convertir_metros("250")
convertir_metros("dos")