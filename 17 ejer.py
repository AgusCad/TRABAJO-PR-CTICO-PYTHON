empleados = {
    1: ("Ana", 30, 3000),
    2: ("Luis", 25, 2500),
    3: ("María", 35, 4000)
}

def salarios(empleados,minimo):
    resultado = {}#crea un diccionario vacio
    for idempleados, (nombre, edad, salario) in empleados.items(): #.items() devuelve pares (clave, valor)
        if salario > minimo:
            resultado[idempleados] = (nombre, edad, salario) #con la misma estructura: clave = id, valor = tupla (nombre, edad, salario)

    return resultado #Al terminar el bucle, devolvemos el diccionario filtrado

print(salarios(empleados, 2500))