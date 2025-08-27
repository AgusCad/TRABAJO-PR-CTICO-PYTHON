def calcular_promedio(*args):
    
    return sum(args) / len(args)

    if len(args) == 0:
        return 0

resultado = calcular_promedio(85, 90, 78, 92)

print("El promedio es: " + str(resultado))
