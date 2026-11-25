# televisores = {"marca": "Samsung", 
#                "precio": 5400000, 
#                "pulgadas": 50, 
#                "color": "negro", 
#                "resolucion": "4K"
#                }

# print(televisores["marca"])
# print(televisores["precio"])
# print(televisores["pulgadas"])
# print(televisores["color"])
# print(televisores["resolucion"])

# print(televisores.get("disponible"))
# print(televisores.get("precio"))
# print(televisores.get("pulgadas"))
# print(televisores.get("color"))
# print(televisores.get("resolucion"))

# televisores["disponible"] = False
# print(televisores["disponible"])

# televisores["precio"] = 6000000
# print(televisores)

# del televisores["disponible"]
# print(televisores)

# print(televisores.keys())
# print(televisores.values())
# print(televisores.items())

# electrodomesticos_cocina = [
#     {"producto":"microondas", 
#      "marca": "LG", 
#      "litros": 22, 
#      "color": "plateado", 
#      "disponible": True},
#      {"producto":"sandwichera", 
#       "marca": "oster", 
#       "color": "negro", 
#       "disponible": True}
# ]

# print(electrodomesticos_cocina)
# print(electrodomesticos_cocina[0]["marca"])
# print(electrodomesticos_cocina[1]["marca"])

# noveno_1 = {"código": "E9011", "nombre": "Fabio", "curso": 1}
# noveno_2 = {"código": "E9021", "nombre": "Andrés", "curso": 2}

# listados = [noveno_1,noveno_2]

# print("Primer estudiante:", listados[0]["nombre"])
# print("Curso estudiante:" , listados[1]["curso"])


# listados[0]["curso"] = 3
# print("Nuevo curso", listados[0]["curso"])

# canales = {"Instagram", "Facebook", "TikTok"}
# print(canales)

# canales.add("LinkedIn")
# print(canales)

# print("Instagram" in canales)

# print("YouTobe" in canales)

# campaña_a = {"Instagram", "Facebook", "TikTok"}
# campaña_b = {"LinkedIn", "YouTube", "TikTok"}

# campaña_c = campaña_a | campaña_b
# print(campaña_c)

# campaña_d = campaña_a & campaña_b
# print(campaña_d)

# campaña_e = campaña_a - campaña_b
# print(campaña_e)

producto_1 = {"nombre": "arroz", 
              "categoria": "granos", 
              "precio": 2500, 
              "cantidad": 20}
producto_2 = {"nombre": "leche", 
              "categoria": "lacteos", 
              "precio": 3800, 
              "cantidad": 15}
producto_3 = {"nombre": "frijol", 
              "categoria": "granos", 
              "precio": 6200, 
              "cantidad": 10}
producto_4 = {"nombre": "queso", 
              "categoria": "lacteos", 
              "precio": 1200, 
              "cantidad": 8}

inventario = [producto_1, producto_2, producto_3, producto_4]
print(inventario)


print(inventario[0]["nombre"])
print(inventario[3]["categoria"])

inventario[0]["precio"] = 3000
print(inventario)

categorias = set()
categorias.add(producto_1["categoria"])
categorias.add(producto_2["categoria"])
categorias.add(producto_3["categoria"])
categorias.add(producto_4["categoria"])

print("Categorias unicas:", categorias)
print("Numero de categorias:", len(categorias))



