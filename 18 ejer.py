ventas_diarias = [200, 450, 300, 400, 350, 500, 600]

def ventasxdia (ventas_diarias):
    return sum(ventas_diarias)
     

def promediofinal (ventas_diarias):
     return sum(ventas_diarias) / len(ventas_diarias)
     
ventasaldia = ventasxdia(ventas_diarias)
promediooficial = promediofinal(ventas_diarias)

print("El total de ventas al dia es: " + str(ventasaldia))
print("El promedio de las ventas es: " + str(promediooficial))