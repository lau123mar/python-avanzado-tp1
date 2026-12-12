from notas import leer_notas, guardar_resumen, estadisticas

def main():
    while True:
        print("1) ver resumen")
        print("2) añadir nuevo alumno")
        print("3) salir")
        opcion = input("Elegí una opción: ")

        if opcion == "1":
            
            datos = leer_notas("notas.txt")
            guardar_resumen((datos), "resumen.txt")
            with open("resumen.txt", "r", encoding="utf-8") as f:
                mejor, conteo = estadisticas(datos)
                if mejor is None:
                    print("No hay alumnos con notas")
                else:
                    print(f"Mejor: {mejor[0]} con: {mejor[1]}")
                print(f"Conteo de alumnos: {conteo}")
                print(f.read())
        elif opcion == "2":
            nombre = input("Ingrese el nombre del alumno: ")
            notas = input("Ingrese las notas separadas por coma: ")
            try:
                lista_notas = [float(nota.strip()) for nota in notas.split(",")]
                with open("notas.txt", "a", encoding="utf-8") as f:
                    f.write(f"{nombre},{','.join(map(str, lista_notas))}\n")
                print("Alumno agregado correctamente.")
            except ValueError:
                print("Error: Por favor, ingrese notas válidas separadas por comas.")
        elif opcion == "3":
            break
        else:
            print("Opción inválida")
if __name__ == "__main__":
    main()