# se usa def para definir funciones. 
# se usa return para devolver el resultado de la función. 

# def clasificar_peso(peso_kg :float, peso_minimo: float, peso_max: float)-> str:
#     if peso_kg < peso_minimo:
#         return "Bajo peso"
#     if peso_kg > peso_max:
#         return "Sobre peso"
#     return "Dentro del rango"

# variable_a = clasificar_peso("12", "20", "25")
# variable_b = clasificar_peso("10", "15", "20")

def suma_numero(numero1: int, numero2: int):
    return numero1 + numero2

numero1 = int(input("Dame el numero 1: "))
numero2 = int(input("Dame el numero 2: "))

def resta_numero(numero1: int, numero2: int):
    return numero1 - numero2

numero1 = int(input("Dame el numero 1: "))
numero2 = int(input("Dame el numero 2: "))

opcion = input("Escribe 1 para suma, o escribe 2 para resta: ")

match opcion:
    case "1":
        print(suma_numero(numero1, numero2))
    case "2":
        print(resta_numero(numero1,numero2))
    case _:
        print("Codigo desconocido")
