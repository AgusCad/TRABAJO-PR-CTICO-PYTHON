def optimizar_rutas(rutas, distancias_max):
    rutas_validas = []

    for ruta, max_dist in zip(rutas, distancias_max):
        origen, destino, distancia = ruta
        if distancia <= max_dist:
            rutas_validas.append(ruta)
    
    return rutas_validas

rutas = [("Madrid", "Barcelona", 620), ("Madrid", "Valencia", 350), ("Barcelona", "Valencia", 350)]
distancias_max = [600, 400, 500]

resultado = optimizar_rutas(rutas, distancias_max)
print(resultado)
