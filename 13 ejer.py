estudiantes = {
    101: {
        "nombre" : "Ana",
        "edad" : 16,
        "calificaciones" : {
            "matemáticas" : 85,
            "ciencias" :  90
        }
    },

    102: {
        "nombre" : "Luis",
        "edad" : 17,
        "calificaciones" : {
            "matemáticas" : 78,
            "ciencias" : 88
        }
    }
}


def promedio_estudiante(estudiantes, matricula) : 

    if matricula in estudiantes:
        notas = estudiantes[matricula]["calificaciones"].values()#recibe todos los valores de calificaciones
        promedio = sum(notas) / len(notas)
        return promedio 
    else :
        None

estudiante1 = (promedio_estudiante(estudiantes, 101))
estudiante2 = (promedio_estudiante(estudiantes,102))

print("El promedio del primer alumno es: " + str(estudiante1))
print("El promedio del primer alumno es: " + str(estudiante2))



