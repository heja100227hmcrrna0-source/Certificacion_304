def convertir(minutos):
    horas = int(minutos // 60)
    resto = int(minutos % 60)
    return horas, resto
try:
    minutos = float(input("Ingresa los Minutos: "))
    horas = convertir(minutos)
    horas, resto = convertir(minutos)
except ValueError:
    print("Tienes que escribir un numero:")
    print("NO PUEDES")
else:
    print(f"{minutos} minutos son {horas} horas")
    print(" FELICIDAES  lo has logrado")
finally:
    print(" -- // EXELENTE programador // -- ")