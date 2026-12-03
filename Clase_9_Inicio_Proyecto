import csv
import statistics

with open("envios_40_registros.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)

    for envio in lector:
        print(envio["guia"], envio["estado"], envio["dias_registrados"])
        
#leer y recorrer un archivo cvs

import csv
with open("envios_40_registros.csv", "r", encoding="utf-8-sig") as archivo:

    lector = csv.DictReader(archivo)

    for envio in lector:
        print("Guia:", envio["guia"])
        print("Estado:", envio["estado"])

#calcular media y moda toiempo de los envios 

import csv
import statistics

dias_registrados = []

with open("envios_40_registros.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)

    for envio in lector:
        dias_registrados.append(int(envio["dias_registrados"]))

moda = statistics.mode(dias_registrados)
mediana = statistics.median(dias_registrados)

print("La moda de los dias registrados de envío es:", moda)
print("La mediana de los dias registrados de envío es:", mediana)

# 1. Imports (líneas 1 a 4)
import csv
import statistics
import matplotlib.pyplot as plt
from collections import Counter

# 2. Su código actual de lectura, moda y mediana
# ...

# 3. Preparar los datos del gráfico (ANTES de plt.figure)
estados = []
with open("envios_40_registros.csv", "r", encoding="utf-8") as archivo:
    for envio in csv.DictReader(archivo):
        estados.append(envio["estado"])

conteo = Counter(estados)
categorias = list(conteo.keys())
cantidades = list(conteo.values())
total = sum(cantidades)
porcentajes = [c / total * 100 for c in cantidades]

# 4. Gráfico (plt.figure, plt.bar, ...) y resumen en consola
# Crear gráfico
plt.figure(figsize=(10, 6))
 
barras = plt.bar(
    categorias,
    cantidades,
    color=["seagreen", "indianred", "cornflowerblue"],
    edgecolor="black",
    linewidth=1
)
 
# Agregar cantidades y porcentajes
for barra, cantidad, porcentaje in zip(
    barras, cantidades, porcentajes
):
    plt.text(
        barra.get_x() + barra.get_width() / 2,
        barra.get_height() + 0.3,
        f"{cantidad} pedidos\n({porcentaje:.1f}%)",
        ha="center",
        fontsize=11,
        fontweight="bold"
    )
 
# Personalizar gráfico
plt.title("Distribución de Estados de los Envíos",
          fontsize=16, fontweight="bold", pad=18)
 
plt.xlabel("Estado del pedido", fontsize=12)
plt.ylabel("Cantidad de pedidos", fontsize=12)
 
plt.ylim(0, max(cantidades) + 5)
 
plt.grid(axis="y", linestyle="--", alpha=0.4)
 
plt.gca().spines["top"].set_visible(False)
plt.gca().spines["right"].set_visible(False)
 
plt.tight_layout()
plt.show()
 
# Mostrar resultados en consola
print("\nRESUMEN DE ESTADOS DE ENVÍOS")
print("----------------------------")
 
for estado, cantidad, porcentaje in zip(
    categorias, cantidades, porcentajes
):
    print(f"{estado}: {cantidad} ({porcentaje:.1f}%)")
 
print(f"Total de envíos: {total}")