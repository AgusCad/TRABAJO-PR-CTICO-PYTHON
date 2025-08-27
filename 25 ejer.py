def analizar_finanzas (**kwargs):
    suma = sum(kwargs.values())#ocupamos el values() para solo mostrar los valores del conjunto
    return suma

suma_final = analizar_finanzas(sueldo=2000, renta=-800, transporte=-150, comida=-300, freelance=500)
print(suma_final)

