def calcular(precio1, precio2, precio3):
    calcular = (precio1 + precio2 + precio3)
    return calcular

def calcular_IVA(calcular):
    calcular_IVA = (calcular * 0.16)
    return calcular_IVA

def VentaTotal(Calcular, Calcular_IVA):
    VentaTotal = (Calcular, Calcular_IVA)
    return VentaTotal

suptotal=calcular(10,10,10)
iva=calcular_IVA(suptotal)
total=VentaTotal(suptotal,iva)
print("venta", suptotal)
print("IVA", iva)
print("Venta as el Iva", total )