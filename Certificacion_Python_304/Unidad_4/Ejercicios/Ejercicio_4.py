texto = input("Divisor del 12: ")
try:
    print(12/int(texto))
except ValueError:
    print("Introduce solo numeros")
except ZeroDivisionError:
    print("No se puede dividir entre zero")