"""ANGEL GABRIEL HARNÁNDEZ JARAMILLO"""
def repartir(total, texto):
    try:
        return total / int(texto)

    except ValueError:
        print("Error: valor inválido")

    except ZeroDivisionError:
        print("Error: división entre cero")

    return None


print(repartir(20, "5"))
print(repartir(20, "0"))
print(repartir(20, "5.5"))