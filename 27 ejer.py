ventas_mensuales = [2000, 2500, 3000, 2800, 3500, 4000, 4200, 3800, 3600, 3900, 4100, 4500]

def operaciones (ventas_mensuales):
    
    total = sum(ventas_mensuales)
    promedio = sum(ventas_mensuales) / len(ventas_mensuales)
    mesmayorganancia = ventas_mensuales.index(max(ventas_mensuales)) + 1 # el +1 es para que no se atrase un mes ya que empieza del 0
    
    diccionario = {
        "total" : total,
        "promedio": promedio,
        "mesmayorganancia": mesmayorganancia
    }
    
    return diccionario 

print(operaciones(ventas_mensuales))
     


