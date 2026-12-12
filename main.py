def leer_notas(ruta):
    resultado = {}
    try:
        with open(ruta, 'r', encoding='utf-8') as f:
            for line in f:
                partes = line.strip().split(',')
                nombre = partes[0].strip()

                if not nombre or len(partes) < 2:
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