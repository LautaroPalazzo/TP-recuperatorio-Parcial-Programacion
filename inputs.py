from inputs import *


cantidad_participantes = 6
cantidad_jurado = 3


def contar_espacios(cadena:str) -> int:
    contador_espacios = 0
    for caracter in cadena:
        if caracter == " ":
            contador_espacios += 1
    return contador_espacios

def contar_caracteres (cadena:str)-> int:
    contador = 0
    for caracter in cadena:
        contador += 1
    return contador

def validar_nombre_completo(nombre_completo:str)-> bool:
    if contar_espacios (nombre_completo) != 1:
        return False
    nombre = ""
    apellido = ""
    espacio_encontrado = False #sirve como bandera
    

    for caracter in nombre_completo:
        if caracter == " ":
            espacio_encontrado = True
        elif espacio_encontrado == False:
            nombre += caracter
        else:
            apellido += caracter
    if contar_caracteres (nombre) < 3: 
        return False
    if contar_caracteres (apellido) < 3:
        return False
    return True

def cargar_nombre_apellido (participantes:list, cantidad_participantes:int) -> bool:
        for i in range (cantidad_participantes): 
            nombres = input (f"ingrese nombre y apellido del participantes{i+1}: ")
            while validar_nombre_completo (nombres) == False:
                nombres = input ("error, reingrese nombre y apellido del participante: ")
            participantes[i] = nombres
    
        return True

def cargar_calificaciones(participantes:list, cantidad_participantes:int, notas:list)-> int:
    nota_valida = [1,2,3,4,5,6,7,8,9,10]
    for i in range (cantidad_participantes): 
        jurado_1 = int (input (f"ingrese la calificacion del jurado 1 para el participante {participantes[i]}: "))
        while jurado_1 not in nota_valida:
            jurado_1 = int (input (f"error, reingrese la calificacion del jurado 1 para el participante {participantes[i]}: "))

        jurado_2 = int (input (f"ingrese la calificacion del jurado 2 para el participante {participantes[i]}: "))
        while jurado_2 not in nota_valida:
            jurado_2 = int (input (f"error, reingrese la calificacion del jurado 2 para el participante {participantes[i]}: "))
        
        jurado_3 = int (input (f"ingrese la calificacion del jurado 3 para el participante {participantes[i]}: "))
        while jurado_3 not in nota_valida:
            jurado_3 = int (input (f"error, reingrese la calificacion del jurado 3 para el participante {participantes[i]}: "))
        notas[i] = [jurado_1, jurado_2, jurado_3]
    return True 
  
def buscar_participante_por_apellido(participantes: list, notas: list, apellido_buscado: str, cantidad_participantes: int) -> list:
    encontrados = [None] * cantidad_participantes
    indice = 0
    largo_buscado = len(apellido_buscado)

    for i in range(cantidad_participantes): 
        nombre_completo = participantes[i]

        apellido = ""
        espacio_encontrado = False

        for c in nombre_completo:                        
            if c == " ":                                #busca el espacio para separar el apellido del nombre
                espacio_encontrado = True
            elif espacio_encontrado:
                apellido += c

        largo_apellido = len(apellido)

        for j in range(largo_apellido - largo_buscado + 1):
            if apellido[j : j + largo_buscado] == apellido_buscado:                             #compara el apellido con el apellido buscado
                encontrados[indice] = (nombre_completo, notas[i])
                indice += 1
                break

    return encontrados


