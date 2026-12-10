estudiantes = []

def registrar_estudiante():
    id_estudiante = input("Digite el numero del documento de identidad del estudiante: ")
    nombre_estudiante = input("Digite el nombre del estudiante: ")
    apellidos_estudiante = input("Digite los apellidos del estudiante: ")
    
    nuevo_estudiante = {
        "id" : id_estudiante,
        "nombre" : nombre_estudiante,
        "apellido" : apellidos_estudiante,
        "notas" : []
    }
    estudiantes.append(nuevo_estudiante)

def registrar_nota():
    id_estudiante_nota = input("Digite el numero de identificacion del estudiante al cual le vas a colocar la nota: ")
    for estudiante in estudiantes:
        if id_estudiante_nota == estudiante["id"]:
            nota = float(input("Digite la calificación para el estudiante: "))
            estudiante["notas"].append(nota)
            print("Nota guardada exitosamente. ")
            break
    else:
        print("Estudiante no entrado. ")
            