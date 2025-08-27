notas_estudiantes = [
    ("Ana", [85, 90, 78]),
    ("Luis", [88, 92, 80]),
    ("María", [75, 85, 70])
]

def notas (notas_estudiantes):
    resultado = {}
    for id, notas in notas_estudiantes:
        resultado[id] = sum(notas) / len(notas)
    
    return resultado

print(notas(notas_estudiantes))