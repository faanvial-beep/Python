# ciclo for

guias = ["G001", "G002", "G003", "G004", "G005", "G006"]

for memo in guias:
    print("Revisando envio:", memo)

# for+range

for consecutivo in range(2):
    print("Revisando envio:", guias[consecutivo])

for consecutivo in range(2, 5):
    print("Revisando envio:", guias[consecutivo])

#contadores 

contador = 0

for guia in guias:
    contador += 1
    print("Revisndo", guia)

print("total:", contador)

#acumulador

distancias = [15, 22, 10, 18]

distancia_total = 0

for distancia in distancias:
    distancia_total += distancia

print("Distancia total:", distancia_total)


#ciclo while

envios = [
    {"estado": "Entregado"},
    {"estado": "En ruta"},
    {"estado": "Devuelto"},
    {"estado": "Entregado"},
    {"estado": "Devuelto"},
    {"estado": "Entregado"}
]

entregado = 0
en_ruta = 0
devueltos = 0

for envio in envios:

    if envio["estado"] == "Entregado":
        entregado += 1

    elif envio["estado"] == "En ruta":
        en_ruta += 1

    else:
        devueltos += 1

print("RESUMEN DE ENVIOS")
print("Entregados:", entregado)
print("En ruta:", en_ruta)
print("Devueltos:", devueltos)


#while

guia = "G001"

intentos = 0
entregado = False

while intentos < 3 and entregado == False:
    intentos += 1

    print("guia", guia)
    print ("intentos de entrega", intentos)

resultado = input("se entrega el paquete? S/N):     ").lower()

if resultado == "s":
    entregado = True
else:
    entregado = False

if entregado:
    print("Envio entregado")
else:
    print("Envio devuelto")


#frecuencia de entrega en tiempo

tiempos = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

grupo_1_3 = 0
grupo_4_6 = 0
grupo_7_9 = 0
grupo_10_12 = 0

for tiempo in tiempos:
    if 1 <= tiempo <=3:
        grupo_1_3 += 1
    elif 4 <= tiempo <= 6:
        grupo_4_6 += 1
    elif 7 <= tiempo <= 9:
        grupo_7_9 += 1
    elif 10 <= tiempo <= 12:
        grupo_10_12 += 1

print("REPORTES DE TIEMPO DE ENTREGA")
print("de 1 a 3 días:", grupo_1_3, "entregas")
print("de 4 a 6 días:", grupo_4_6, "entregas")
print("de 7 a 9 días:", grupo_7_9, "entregas")
print("de 10 a 12 días:", grupo_10_12, "entregas")

