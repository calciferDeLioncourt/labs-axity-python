
def filterByPairs(lista):
    return [( x * 2 ) for x in lista if x % 2 == 0]

def getActiveUserNames(users):
    return [user["nombre"] for user in users if user["activo"]]

def ejercicios():
    # Ejercicio 1: Filtrar números pares y dublicarlos
    numeros = [1, 2, 3, 4, 5, 6]
    pares = filterByPairs(numeros)
    print("Números pares:", pares)

    # Ejercicio 2: Obtener nombre de usuarios activos
    usuarios = [
        {"nombre": "Alberto", "activo": True},
        {"nombre": "Eduardo", "activo": False},
        {"nombre": "María", "activo": True},
    ]
    nombres_activos = getActiveUserNames(usuarios)
    print("Nombres de usuarios activos:", nombres_activos)

    # Ejercicio 3: Elimina duplicados

    lista_con_duplicados = [1, 2, 2, 3, 4, 4, 5]
    lista_sin_duplicados = list(set(lista_con_duplicados))
    print("Lista sin duplicados:", lista_sin_duplicados)

    # Ejercicio 4: intercambia valores
    a = 10
    b = 20
    a, b = b, a
    print("Valor de a:", a)
    print("Valor de b:", b)

    # Ejercicio 5: Procesar datos combinando Todo

    usuarios = [
        {"nombre": "Ana", "edad": 25},
        {"nombre": "Luis", "edad": 17},
        {"nombre": "Marta", "edad": 30},
        {"nombre": "Ana", "edad": 25},
    ]

    #Eliminar duplicados (por nombre)
    usuarios_unicos = {user["nombre"]: user for user in usuarios}.values()
    #Obtener solo mayores de edad
    mayores_de_edad = [user for user in usuarios_unicos if user["edad"] >= 18]
    #Devolver lista de nombres
    nombres_mayores = [user["nombre"] for user in mayores_de_edad]
    print("Nombres de usuarios mayores de edad:", nombres_mayores)