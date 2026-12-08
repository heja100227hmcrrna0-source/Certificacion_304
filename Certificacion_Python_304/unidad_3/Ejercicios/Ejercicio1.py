# Solicitamos el dato cliente
cliente = input("nombre: ") . strip()# strip() para eliminar espacios en blanco al inicio y al final
# Solicitamos  el dato cantidad
cantidad = int(input("Cantidad: "))
# Solicitamos el dato precio
precio = float(input("Precio por unidad: "))
# Calculamos el subtotal
subtotal = cantidad*precio
# Mostramos el resultado en pantalla
print(f"{cliente} |subtotal| {subtotal:.2f}")