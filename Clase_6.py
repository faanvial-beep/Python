cantidad_productos = 3
if cantidad_productos > 4:
    print("productos disponobles")

total_compra = 100000
if total_compra < 100000:
    print("Descuento autorizado")
else:
    print("No aplica descuento")

nota_final = 2.99
if nota_final >= 3.0:
    print("Aprobado")
else:
    print("Reprobado")

nota_final = 3.5
if nota_final > 4.5:
    print("Desempeño superior")
elif nota_final > 3.9:
    print("Desempeño Alto")
elif nota_final >= 3.0:
    print("Desempeño básico")
else:
    print("Desempeño bajo")

total_compra = 15000
cliente_frecuente = True

if total_compra >= 100000 and cliente_frecuente:
    print("Descuento autorizado")
else:
    print("No cumple las condiciones")
