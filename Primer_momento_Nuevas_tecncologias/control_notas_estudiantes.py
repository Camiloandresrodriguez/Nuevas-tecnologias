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