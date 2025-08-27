biblioteca = {
    "El señor de los anillos": {"autor": "J.R.R. Tolkien", "año": 1954, "género": "Fantasía"},
    "Cien años de soledad": {"autor": "Gabriel García Márquez", "año": 1967, "género": "Realismo mágico"},
    "El código Da Vinci": {"autor": "Dan Brown", "año": 2003, "género": "Suspenso"}
}

def informacion (biblioteca):

    for pelicula, datos in biblioteca.items():#clave y valor
        resultados = []
        if datos["año"] > 2000:
            resultados.append({ #agrega un elemento al final de la lista
                "titulo": pelicula,
                "autor": datos["autor"],
                "año": datos["año"],
                "género": datos["género"]
            })
    
    return resultados

print(informacion(biblioteca))
