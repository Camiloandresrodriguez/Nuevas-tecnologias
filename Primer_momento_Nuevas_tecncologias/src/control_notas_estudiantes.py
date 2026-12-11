from colorama import Fore, Back, Style, init
init(autoreset=True)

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
            print(Fore.GREEN + "Nota guardada exitosamente. ")
            break
    else:
        print(Fore.RED + "Estudiante no encontrado. ")

def ver_promedios():
    if not estudiantes:
        print(Fore.RED + "No hay estudiantes registrados.")
        return
    for estudiante in estudiantes:
        if estudiante["notas"]:
            promedio = sum(estudiante["notas"]) / len(estudiante["notas"])
            print(Fore.GREEN + f"Estudiante: {estudiante['nombre']} {estudiante['apellido']}, Promedio: {promedio:.2f}")
        else:
            print(Fore.RED + f"Estudiante: {estudiante['nombre']} {estudiante['apellido']}, Promedio: No hay notas registradas.")

def estado_aprobacion():
    if not estudiantes:
        print(Fore.RED + "No hay estudiantes registrados.")
        return
    for estudiante in estudiantes:
        if estudiante["notas"]:
            promedio = sum(estudiante["notas"]) / len(estudiante["notas"])
            estado = "Aprobado" if promedio >= 3.0 else "Reprobado"
            print(Fore.GREEN + f"Estudiante: {estudiante['nombre']} {estudiante['apellido']}, Estado: {estado}")
        else:
            print(Fore.RED + f"Estudiante: {estudiante['nombre']} {estudiante['apellido']}, Estado: No hay notas registradas.")

def menu():
    while True:
        print(
            '''
            ---------- Control de notas para estdudiantes -----------
            1. Registrar Estudiante.
            2. Registrar nota. 
            3. calcular y ver promedios.
            4. estado de aprobacion
            5. Salir
            ---------------------------------------------------------
            '''
        )
        opcion = input("Digite el numero (1, 2, 3, 4 o 5) de la opcion a la cual quieres ingresar: ")
        match opcion:
            case "1":
                registrar_estudiante()
                print(Fore.GREEN + "Registro guardado exitosamente. ")
            case "2":
                registrar_nota()
            case "3":
                ver_promedios()
            case "4":
                estado_aprobacion()
            case "5":   
                print(Fore.GREEN + "Saliendo del menu... hasta pronto. ")
                break
            case _:
                print(Fore.RED + "Opcion invalida, por favor intente nuevamente digitando una opcion correcta. ")

        input(Fore.YELLOW + "\nPresione Enter para volver al menú..." + Style.RESET_ALL)

if __name__ == "__main__":
    menu()