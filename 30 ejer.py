def configurar_perfiles(usuarios, **kwargs):
    perfiles = {}  # diccionario final

    for usuario in usuarios:
        configuraciones = [f"{clave}: {valor}" for clave, valor in kwargs.items()]
        perfiles[usuario] = configuraciones

    return perfiles


usuarios = ["Ana", "Luis", "María"]
resultado = configurar_perfiles(usuarios, idioma="es", modo_oscuro=True, notificaciones=False)

print(resultado)
