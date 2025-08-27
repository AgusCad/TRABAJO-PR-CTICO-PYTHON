
def configurar_app (**kwargs):
     config = {
        "modo_oscuro": False,
        "idioma": "es",
        "notificaciones": True
    }
     config.update(kwargs)#lo que hace es actualizar un diccionario con otro.
     return config

config_final = configurar_app(modo_oscuro=True, idioma="en", notificaciones=False)
print(config_final)