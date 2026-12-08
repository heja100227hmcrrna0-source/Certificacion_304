# Guardar el texto "Teclado" en ñla variablke producto
producto="Teclado"
# Declramos la variable precio y le asigmamos 83.30
precio=83.30
# Declarmos la variable total
total=precio*3
# Declraamos la varible descuento
descuento=0.15
des=total*descuento
#Mostramos el resultado en pantalla
print(f"{producto}:${total:.2f}")
# Mostramos el resultado en ppantalla con f-string y .format
print("{}:${:.2f}" .format(producto,total))
print("Descuento:$",format(descuento,".0%"))
print("{}:${:.2f}" .format(producto,des))