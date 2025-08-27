paquetes = [
    ("Paris", 200, 5),
    ("Roma", 150, 4),
    ("Londres", 180, 3)
]

def precio (paquetes):
    resultado = {}

    for destino, precio, dias in paquetes:
        resultado[destino] = precio * dias
    return resultado

resultado_final = precio(paquetes)
print(resultado_final)
