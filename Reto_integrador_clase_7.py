flota = [
    {"codigo": "V-101", "kilometraje": 320},
    {"codigo": "V-102", "kilometraje": 780},
    {"codigo": "V-103", "kilometraje": 1250},
    {"codigo": "V-104", "kilometraje": 1680},
    {"codigo": "V-105", "kilometraje": 450},
    {"codigo": "V-106", "kilometraje": 920},
    {"codigo": "V-107", "kilometraje": 1420},
    {"codigo": "V-108", "kilometraje": 1850},
    {"codigo": "V-109", "kilometraje": 610},
    {"codigo": "V-110", "kilometraje": 1100},
    {"codigo": "V-111", "kilometraje": 250},
    {"codigo": "V-112", "kilometraje": 1550}
]

uso_reciente = 0
seguimiento = 0
programar_revision = 0
prioridad_alta = 0

kilometraje_total = 0

print("REPORTE DE MANTENIMIENTO PREVENTIVO")

for vehiculo in flota:

    if 0 <= vehiculo["kilometraje"] <= 499:
        vehiculo["categoria"] = "Uso reciente"
        uso_reciente += 1

    elif 500 <= vehiculo["kilometraje"] <= 999:
        vehiculo["categoria"] = "Seguimiento"
        seguimiento += 1

    elif 1000 <= vehiculo["kilometraje"] <= 1499:
        vehiculo["categoria"] = "Programar revisión"
        programar_revision += 1

    else:
        vehiculo["categoria"] = "Prioridad alta"
        prioridad_alta += 1

    kilometraje_total += vehiculo["kilometraje"]

cantidad = len(flota)
promedio = kilometraje_total / cantidad

print("0 a 499 km (Uso reciente):", uso_reciente, "vehículos")
print("500 a 999 km (Seguimiento):", seguimiento, "vehículos")
print("1.000 a 1.499 km (Programar revisión):", programar_revision, "vehículos")
print("1.500 a 1.999 km (Prioridad alta):", prioridad_alta, "vehículos")

print("Total de vehículos:", cantidad)
print("Kilometraje acumulado:", kilometraje_total, "km")
print("Kilometraje promedio:", round(promedio, 2), "km")
print("Vehículos que requieren atención (revisión + prioridad alta):", programar_revision + prioridad_alta)   

continuar = input("¿Desea consultar un vehículo? (S/N):     ").strip().lower()

while continuar == "s":

    codigo_buscado = input("Ingrese el código del vehículo (ejemplo V-101):     ").strip().upper()

    encontrado = False

    for vehiculo in flota:
        if vehiculo["codigo"] == codigo_buscado:
            encontrado = True
            print("Vehículo:", vehiculo["codigo"])
            print("Kilómetros:", vehiculo["kilometraje"], "km")
            print("Estado:", vehiculo["categoria"])
    continuar = input("¿Desea consultar otro vehículo? (S/N): ").strip().lower()