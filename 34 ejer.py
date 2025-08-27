def analizar_encuestas(encuestas):
    resultados = {}

    for pregunta, respuestas in encuestas.items():
        frecuencia = {}
        for respuesta in respuestas:
            if respuesta in frecuencia:
                frecuencia[respuesta] += 1
            else:
                frecuencia[respuesta] = 1
        resultados[pregunta] = frecuencia

    return resultados

encuestas = {
    "¿Cómo califica el servicio?": [5, 4, 5, 3, 5, 4],
    "¿Recomendaría nuestro producto?": [1, 1, 0, 1, 1, 0]
}

resultado = analizar_encuestas(encuestas)
print(resultado)
