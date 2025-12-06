from funciones import *
##################################################
def calcular_promedio(lista_notas: list) -> float:
    total = 0
    cantidad = 3
    for nota in lista_notas:
        total += nota
    return total / cantidad


def sumar(lista_notas: list) -> int:
    total = 0
    for nota in lista_notas:
        total += nota
    return total

##################################################



def mostrar_participantes_promedio(participante:str, promedio:float, promedio_minimo:int) -> bool:
    if promedio > promedio_minimo:
        print(f"Participante: {participante} | Promedio: {promedio:.2f}")
        return True
    else:
        return False

def calcular_participantes_promedio(participantes:list, notas:list, promedio_minimo:int) -> bool:
    retorno = False
    
    if type(participantes) == list and len(participantes) > 0 and type(notas) == list and len(notas) > 0:
        for i in range(len(participantes)):
            promedio = calcular_promedio(notas[i])

            if mostrar_participantes_promedio(participantes[i], promedio, promedio_minimo):
                retorno = True
        if not retorno:
            print(f"No se encontraron participantes con promedio mayor a {promedio_minimo}")    

    return retorno



##################################################



def jurado_mas_estricto(participantes:list, notas:list, cantidad_participantes:int, cantidad_jurado:int) -> int:
    total_jurado = [0] * cantidad_jurado
    
    for i in range (cantidad_participantes):
        for j in range (cantidad_jurado):
            total_jurado[j] += notas[i][j]

    jurado_estricto = 0
    nota_menor = total_jurado[0]

    for j in range (1, cantidad_jurado):
        if total_jurado[j] < nota_menor:
            nota_menor = total_jurado[j]
            jurado_estricto = j
            
    return jurado_estricto 



##################################################



def mostrar_ganador(participantes: list, notas: list, cantidad_participantes: int):
    promedios = [0] * cantidad_participantes
    ganadores = [None] * cantidad_participantes

    for i in range(cantidad_participantes):
        promedios[i] = calcular_promedio(notas[i])
    
    max_promedio = promedios[0]
    for i in range(1, cantidad_participantes): #se coloca el 1 para no comparar el primer valor consigo mismo (0)
        if promedios[i] > max_promedio:
            max_promedio = promedios[i]

    for i in range(cantidad_participantes):
        if promedios[i] == max_promedio:
            ganadores[i] = (participantes[i], promedios[i])

    return ganadores



##################################################



def ordenar_numeros_mayor_menor(array_numeros: list, cantidad: int) -> list:

    array_ordenado = [0] * cantidad
    
    for i in range(cantidad):
        array_ordenado[i] = array_numeros[i]                 

    for i in range(cantidad - 1):

        for j in range(cantidad - 1 - i):

            if array_ordenado[j] < array_ordenado[j + 1]:

                temporal = array_ordenado[j]              
                array_ordenado[j] = array_ordenado[j + 1] 
                array_ordenado[j + 1] = temporal          
    
    return array_ordenado
