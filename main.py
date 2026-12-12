from notas import leer_notas, estadisticas

mejor, conteo = estadisticas(leer_notas("notas.txt"))
print(mejor)
print(conteo)
