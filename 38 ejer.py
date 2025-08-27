def actualizar_suscripcion(suscripciones, usuario, suscripcion, **kwargs):

    if usuario not in suscripciones:
        suscripciones[usuario] = []


    suscripciones[usuario].append(suscripcion)

    if kwargs:

        if isinstance(suscripciones[usuario][-1], dict):
            suscripciones[usuario][-1].update(kwargs)
        else:

            suscripciones[usuario].append(kwargs)

    return suscripciones

suscripciones = {
    "Jose": ["mensual", "anual"],
    "Ana": ["mensual"]
}

resultado = actualizar_suscripcion(suscripciones, usuario="Luis", suscripcion="mensual", auto_renovacion=True)
print(resultado)
