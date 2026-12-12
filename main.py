from notas import leer_notas, promedio

datos = leer_notas("notas.txt")
print(datos)

for nombre, notas in datos.items():
    try:
        print(nombre, promedio(notas))
    except ValueError:
        print(nombre, "sin notas")