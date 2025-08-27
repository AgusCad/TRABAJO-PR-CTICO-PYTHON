
def organizar_eventos (*args):
    for i, evento in enumerate(args, start=1):#enumerate recorre una lista competa. El start es para que comience de un tal número 
        print(i, evento)

organizar_eventos("Concierto", "Exposición de arte", "Conferencia")