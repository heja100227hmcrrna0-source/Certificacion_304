def calcular_promedio(*calificaciones):
    return sum(calificaciones)/ len (calificaciones)
num1 = float(input("Introduce el primer número: "))
num2 = float(input("Introduce el segundo número: "))
num3 = float(input("Introduce el tercer número: "))
num4 = float(input("Introduce el tercer número: "))
print("El promedio es:", calcular_promedio (num1,num2,num3,num4))