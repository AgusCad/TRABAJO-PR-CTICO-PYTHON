def nueva_reserva(reservas, fecha, nombre, habitacion, precio):

    reservas_dia = reservas.get(fecha, [])
    

    for _, hab, _ in reservas_dia:
        if hab == habitacion:
            return f"La habitación {habitacion} ya está ocupada el {fecha}."
    
    reservas_dia.append((nombre, habitacion, precio))
    reservas[fecha] = reservas_dia  # actualizar el diccionario
    return f"Reserva de {nombre} para la habitación {habitacion} en {fecha} realizada con éxito."


reservas = {
    "2024-08-15": [("Juan", 101, 150), ("Ana", 102, 180)],
    "2024-08-16": [("Luis", 101, 150)]
}

print(nueva_reserva(reservas, "2024-08-15", "María", 103, 200))
print(nueva_reserva(reservas, "2024-08-15", "Pedro", 101, 150)) 


print(reservas)
