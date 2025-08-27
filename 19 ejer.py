resultados = {
    "Equipo A": (3, 2),
    "Equipo B": (1, 1),
    "Equipo C": (4, 0)
}

def goles_anotados (resultados):
    goleshechos = 0
    golesrecibidos = 0

    for equipo, (golaFavor, golRecibido) in resultados.items():#items devuelve clave y valor
        goleshechos = goleshechos + golaFavor
        golesrecibidos = golesrecibidos + golRecibido
    
    return goleshechos, golesrecibidos
    

favor, contra = goles_anotados(resultados)

print("Los goles anotados son: " + str(favor))
print("Los goles recibidos son:" + str(contra))

