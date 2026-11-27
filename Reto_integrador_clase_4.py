#reto integrador 
#áre educación
#notas del periodo

area = "educación"
asignatura = "matemáticas"
grado = "tercero"
notas = [3.5, 2.0, 2.3, 1.8, 4.0, 3.3, 4.5, 3.0, 3.3, 3.3, 2.5, 3.0, 1.0]

total = sum(notas)
cantidad = len(notas)
promedio = total / cantidad

ordenadas = sorted(notas)
mitad = cantidad // 2
mediana = ordenadas[mitad]
frecuencia = notas.count(3.3)


print("ANALIZADOR DE NOTAS -", asignatura.upper(), grado.upper())
print("Área:", area)
print("Notas registradas:", notas)
print("Notas ordenadas:", ordenadas)
print("Cantidad de estudiantes:", cantidad)
print("Promedio del grado:", round(promedio, 2))
print("Mediana:", mediana)
print("Frecuencia del grado", 3.3, ":", frecuencia)

