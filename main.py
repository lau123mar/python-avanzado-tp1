from notas import leer_notas, promedio, estado

datos = leer_notas("notas.txt")

for nombre, notas in datos.items():
    try:
        prom = promedio(notas)
        print(nombre, prom, estado(prom))
    except ValueError:
        print(nombre, "sin notas")


