puntuaciones = [("Ana", 85), ("Luis", 90), ("María", 78)]

def max_puntuacion (puntuaciones):
    return sorted(puntuaciones, key = lambda x : x[1], reverse=True)#reverse=True lo ocupamos para invertir la lista

lista_final = max_puntuacion(puntuaciones)
print(lista_final)
    