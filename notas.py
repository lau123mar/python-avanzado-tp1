def leer_notas(ruta):
    resultado = {}
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            for line in f:
                partes = line.strip().split(',')
                nombre = partes[0].strip()

                if not nombre:
                    print(f"Línea inválida, se saltea: {line.strip()!r}")
                    continue

                try:
                    notas = [float(texto) for texto in partes[1:]]
                except ValueError:
                    print(f"Línea inválida, se saltea: {line.strip()!r}")
                    continue

                resultado[nombre] = notas
    except FileNotFoundError:
        print(f"No existe el archivo: {ruta}")

    return resultado
def promedio(notas):
    if not notas:
        raise ValueError("La lista de notas está vacía")
    return sum(notas) / len(notas)

def estado(prom):
    if prom >= 8.0:
        return "Promociona"
    elif prom >= 6.0:
        return "Aprueba"
    else: 
        return "Recupera"
def guardar_resumen(notas, ruta):
    with open(ruta, 'w', encoding='utf-8') as f:
       for nombre, lista_notas in notas.items():
           try:
               prom = promedio(lista_notas)
               est = estado(prom)
               f.write(f"{nombre}: {round(prom, 2)} ({est})\n")
           except ValueError:
              f.write(f"{nombre}: sin notas\n")

def estadisticas(notas):
     mejor = None
     conteo = {"Promociona": 0, "Aprueba": 0, "Recupera": 0, "sin notas": 0}
     for nombre, lista_notas in notas.items():
        try:
          prom = promedio(lista_notas)
          conteo[estado(prom)] += 1
          if mejor is None or prom > mejor[1]:
             mejor = (nombre, prom)
        except ValueError:
            conteo["sin notas"] += 1
            continue
     return mejor, conteo