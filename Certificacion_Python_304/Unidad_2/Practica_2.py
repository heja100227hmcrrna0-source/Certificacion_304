# Angel Gabriel Hernández Jaramillo
def promedio(numero1, numero2, numero3):
    resultado=(numero1 + numero2 + numero3)/3
    if resultado > 10:
        raise ValueError("El numero no debe de ser mayor a 10")
    return resultado

numerosoli1=float(input("Ingresa el numero --> 1"))
numerosoli2=float(input("Ingresa el numero --> 2"))
numerosoli3=float(input("Ingresa el numero -->3"))

print("El promedio es:", promedio(numerosoli1,numerosoli2,numerosoli3))

