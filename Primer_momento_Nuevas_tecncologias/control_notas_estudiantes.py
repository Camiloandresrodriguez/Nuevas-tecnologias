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
            
def menu():
    while True:
        print(
            '''
            ---------- Control de notas para estdudiantes -----------
            1. Registrar Estudiante.
            2. Registrar nota. 
            3. ver promedios y estado de aprobacion.
            4. Salir
            ---------------------------------------------------------
            '''
        )
        opcion = input("Digite el numero (1, 2, 3 o 4) de la opcion a la cual quieres ingresar: ")
        match opcion:
            case "1":
                registrar_estudiante()
                print("Registro guardado exitosamente. ")
            case "2":
                registrar_nota()
            case "3":
                print("promedios")
            case "4":
                print("Saliendo del menu... hasta pronto. ")
                break
            case _:
                print("Opcion invalida, por favor intente nuevamente digitando una opcion correcta. ")

if __name__ == "__main__":
    menu()