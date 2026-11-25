# Priorizador de solicitudes administrativas
# Cambie "estado" o "dias_pendiente" en el diccionario y ejecute de nuevo

solicitud = {
    "codigo": "ADM-004",
    "tipo": "Actualización de datos",
    "area_solicitante": "Talento Humano",
    "dias_pendiente": 2,
    "estado": "Cerrada"   # "Pendiente" o "Cerrada"
}

# Primero se revisa si está cerrada, porque ya no necesita gestión
if solicitud["estado"] == "Cerrada":
    print("CERRADA")

# 5 días o más pendiente
elif solicitud["dias_pendiente"] >= 5:
    print("URGENTE")

# and: deben cumplirse las dos condiciones (entre 2 y 4 días)
elif solicitud["dias_pendiente"] >= 2 and solicitud["dias_pendiente"] <= 4:
    print("PRIORITARIA")

# Si no cumple ninguna regla anterior
else:
    print("NORMAL")