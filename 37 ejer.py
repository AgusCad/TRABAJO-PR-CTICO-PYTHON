def hashtags_populares(hashtags, tendencias, umbral):

    frecuencia_dict = dict(tendencias)
    
    populares = [tag for tag in hashtags if frecuencia_dict.get(tag, 0) > umbral]
    
    return list(set(populares))

hashtags = ["#verano", "#moda", "#viajes", "#verano", "#moda", "#tecnologia"]
tendencias = [("#verano", 120), ("#moda", 80), ("#tecnologia", 150)]

resultado = hashtags_populares(hashtags, tendencias, umbral=100)
print(resultado)
