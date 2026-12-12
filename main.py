def leer_notas(notas):
    resultado = {}
    with open(notas, 'r', encoding='utf-8') as f:
        for line in f:
            partes = line.strip().split(',')
            nombre = partes[0]
            try:
                notas = []
                for texto in partes[1:]:
                    notas.append(float(texto))
                resultado[nombre] = notas
            except ValueError:
                print(f"linea invalida se saltea: {line.strip()}.")
    return resultado