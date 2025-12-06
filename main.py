from inputs import *
from funciones import *
import os
participantes = [""] * cantidad_participantes
notas = [[0] * cantidad_jurado for i in range(cantidad_participantes)]
lista = [""] * cantidad_participantes

nombres_cargados = False
calificaciones_cargadas = False

array_numeros = [45, 12, 78, 23, 56, 89, 34, 67, 90, 15]
cantidad_numeros = 10


def mostrar_menu_():
    print("1. Cargar nombre y apellido")
    print("2. Cargar calificaciones")
    print("3. Mostrar calificaciones")
    print("4. Participantes con promedio > 4")
    print("5. Participantes con promedio > 8")
    print("6. Jurado más estricto")
    print("7. Mostrar ganador")
    print("8. Buscar participante por apellido")
    print("9. Ordenar números")
    print("10. Salir")


while True:

    mostrar_menu_()
    opcion = int(input("Ingrese una opcion del 1 al 10: "))
    while opcion < 1 or opcion > 10:
        opcion = int(input("Reingrese su opcion (1-10): "))



    if opcion == 1:
        exito = cargar_nombre_apellido(participantes, cantidad_participantes)
        if exito:
            nombres_cargados = True
            print("Nombres cargados exitosamente.")
    
    elif opcion == 2 and nombres_cargados == True:
        exito = cargar_calificaciones(participantes, cantidad_jurado, notas)
        if exito:
            calificaciones_cargadas = True
            print("Calificaciones cargadas exitosamente.")

    elif opcion == 3 and nombres_cargados == True and calificaciones_cargadas == True:
            print (mostar_calificaciones(participantes, cantidad_jurado, notas))

    elif opcion == 4 and nombres_cargados == True and calificaciones_cargadas == True:
            exito = calcular_participantes_promedio(participantes, notas, 4)
            if not exito:
                print(f"No se encontraron participantes con promedio mayor a 4")

    elif opcion == 5 and nombres_cargados == True and calificaciones_cargadas == True:
        exito = calcular_participantes_promedio(participantes, notas, 8)
        if not exito:
            print(f"No se encontraron participantes con promedio mayor a 8")
        
    elif opcion == 6 and nombres_cargados == True and calificaciones_cargadas == True:
        jurado_estricto = jurado_mas_estricto(participantes, notas, cantidad_participantes, cantidad_jurado)
        print(f"El jurado más estricto es el jurado número: {jurado_estricto + 1}")

    elif opcion == 7 and nombres_cargados == True and calificaciones_cargadas == True:
        ganadores = mostrar_ganador(participantes, notas, cantidad_participantes)
        print("=== GANADOR(ES) ===")
        contador = 0

        for g in ganadores:
            if g is not None:       #g es cada elemento de la lista ganadores.
                nombre, promedio = g
                print(f"- {nombre} | Promedio: {promedio:.2f}") 
                contador += 1

        if contador > 1:
            print("Hay un EMPATE, aún no hay un ganador definitivo.")


    elif opcion == 8 and nombres_cargados == True and calificaciones_cargadas == True:
        apellido = input("Ingrese el apellido a buscar: ")

        resultados = buscar_participante_por_apellido(participantes, notas, apellido, cantidad_participantes)

        print("\n=== RESULTADOS ===")
        encontrados = False

        for item in resultados:
            if item is not None:
                nombre, notas_participante = item
                print(f"- {nombre} | Notas: {notas_participante}")
                encontrados = True

        if not encontrados:
            print("No se encontraron participantes con ese apellido.")

    elif opcion == 9 and nombres_cargados == True and calificaciones_cargadas == True:

        print("=== ORDENAMIENTO DE NUMEROS ===")
        print("Array original:")
        mensaje_original = ""
        for i in range(cantidad_numeros):
            if i < cantidad_numeros - 1:
                mensaje_original = mensaje_original + str(array_numeros[i]) + ", "
            else:
                mensaje_original = mensaje_original + str(array_numeros[i])
        print(mensaje_original)

        array_ordenado = ordenar_numeros_mayor_menor(array_numeros, cantidad_numeros)               
    
        print("Array ordenado de mayor a menor:")                                                 
        mensaje_ordenado = ""
        for i in range(cantidad_numeros):
            if i < cantidad_numeros - 1:
                mensaje_ordenado = mensaje_ordenado + str(array_ordenado[i]) + ", "
            else:
                mensaje_ordenado = mensaje_ordenado + str(array_ordenado[i])
        print(mensaje_ordenado)
        print("------------------------------------------")

    elif opcion == 10:
        print("Saliendo del menu completo...")
        break
    else:
        print(f"no se puede acceder a la opcion {opcion} porque primero deben cargarse los datos.")
    input("Presione Enter para continuar...")
    os.system("cls")
