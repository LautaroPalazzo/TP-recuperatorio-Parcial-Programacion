from inputs import *
from funciones import *
participantes = [""] * cantidad_participantes
notas = [""] * cantidad_participantes
lista = [""] * cantidad_participantes

nombres_cargados = False
calificaciones_cargadas = False

# Array hardcodeado 
array_numeros = [45, 12, 78, 23, 56, 89, 34, 67, 90, 15]
cantidad_numeros = 10

def mostrar_menu(nombres_cargados, calificaciones_cargadas):
    opciones_disponibles = [0] * 3
    cantidad_opciones = 0
    
    if not nombres_cargados:
        print("1. Cargar nombre y apellido")
        opciones_disponibles[cantidad_opciones] = 1
        cantidad_opciones = cantidad_opciones + 1
    
    if not calificaciones_cargadas:
        numero_opcion = cantidad_opciones + 1
        print(f"{numero_opcion}. Cargar calificaciones")
        opciones_disponibles[cantidad_opciones] = 2
        cantidad_opciones = cantidad_opciones + 1
    
    if cantidad_opciones > 0 or (nombres_cargados and calificaciones_cargadas):
        numero_opcion = cantidad_opciones + 1
        print(f"{numero_opcion}. Mostrar menu completo")
        opciones_disponibles[cantidad_opciones] = 3
        cantidad_opciones = cantidad_opciones + 1
    
    return opciones_disponibles, cantidad_opciones

def mostrar_menu_():
    print("--------------MENU PRINCIPAL--------------")
    print("------------------------------------------")
    print("1. Mostrar calificaciones                -")
    print("2. Participantes con promedio > 4        -")
    print("3. Participantes con promedio > 8        -")
    print("4. Jurado más estricto                   -")
    print("5. Mostrar ganador                       -")
    print("6. Buscar participante por apellido      -")
    print("7. Ordenar números                       -")
    print("8. Salir                                 -")
    print("------------------------------------------")

while True:
        opciones_disponibles, cantidad_opciones = mostrar_menu(nombres_cargados, calificaciones_cargadas)
        
        if cantidad_opciones == 0:
            break
        
        max_opcion = cantidad_opciones
        opcion = int(input(f"Ingrese una opcion del 1 al {max_opcion}: "))
        while opcion < 1 or opcion > max_opcion:
            opcion = int(input(f"Reingrese su opcion (1-{max_opcion}): "))

        opcion_real = opciones_disponibles[opcion - 1]

        if opcion_real == 1:
            exito = cargar_nombre_apellido(participantes, cantidad_participantes)
            if exito:
                print("Participantes cargados correctamente")
                nombres_cargados = True
                
        elif opcion_real == 2:
            exito = cargar_calificaciones(participantes,cantidad_participantes, notas)
            if exito:
                print("Calificaciones cargadas correctamente")
                calificaciones_cargadas = True

        elif opcion_real == 3:
            if not nombres_cargados or not calificaciones_cargadas:
                print("Error: Debe completar ambas secciones (nombres y calificaciones) antes de acceder al menu completo.")
                if not nombres_cargados:
                    print("- Falta cargar nombres y apellidos")
                if not calificaciones_cargadas:
                    print("- Falta cargar calificaciones")
            else:
                while True:

                    mostrar_menu_()
                    opcion = int(input("Ingrese una opcion del 1 al 8: "))
                    while opcion < 1 or opcion > 8:
                        opcion = int(input("Reingrese su opcion (1-8): "))



                    if opcion == 1:
                        for i in range (cantidad_participantes):
                            print(f"Cargando calificaciones para el participante: {participantes[i]}")
                            print (notas[i])
                            print("------------------------------------------")

                    elif opcion == 2:
                        exito = participantes_promedio_mayor_4(participantes, notas, cantidad_participantes)
                        print("Los participantes con promedio mayor a 4 son: ")
                        for participante in exito:
                            if participante is not None:
                                nombre, promedio = participante
                                print(f"- {nombre} | promedio: {promedio:.2f}")
                        print("------------------------------------------")

                    elif opcion == 3:
                        exito = participantes_promedio_mayor_8(participantes, notas, cantidad_participantes)
                        print("Los participantes con promedio mayor a 8 son: ")
                        for participante in exito:
                            if participante is not None:
                                nombre, promedio = participante
                                print(f"- {nombre} | promedio: {promedio:.2f}")
                        print("------------------------------------------")

                    elif opcion == 4:
                        jurado_estricto = jurado_mas_estricto(participantes, notas, cantidad_participantes, cantidad_jurado)
                        print(f"El jurado más estricto es el jurado número: {jurado_estricto}")
                        print("------------------------------------------")

                    elif opcion == 5:
                        ganadores = mostrar_ganador(participantes, notas, cantidad_participantes)

                        print("=== GANADOR(ES) ===")

                        contador = 0

                        for g in ganadores:
                            if g is not None:      
                                nombre, promedio = g
                                print(f"- {nombre} | Promedio: {promedio:.2f}") 
                            contador += 1
                        print("------------------------------------------")
                        if contador > 1:
                            print("Hay un EMPATE, aún no hay un ganador definitivo.")

                    elif opcion == 6:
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
                        print("------------------------------------------")
                    elif opcion == 7:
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
                    elif opcion == 8:
                        print("Saliendo del menu completo...")
                        break

    
    