inventario = [50, 30, 20, 10]
ventas = [5, 10, 5, 2]

def actualizacion (inventario, ventas): #zip se utiliza para unir dos listas
    actualizado = []
    for stock, vendidos in zip(inventario, ventas):
        actualizado.append(stock - vendidos)#el append se utiliza para agregar elementos a la lista
    return actualizado

actu_final = actualizacion(inventario, ventas)
print(actu_final)