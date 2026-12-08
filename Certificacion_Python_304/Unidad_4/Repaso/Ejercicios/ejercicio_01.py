"""ANGEL GABRIEL HARNÁNDEZ JARAMILLO"""
def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return 0

print(convertir("ocho"))
print(convertir("8"))