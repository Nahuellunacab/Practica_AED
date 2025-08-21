import SOPORTE_G110

_author_ = 'grupo G110 AED'


# INICIO DEL JUEGO
def juego():
    print('><' * 51)
    print('><' * 22, 'INICIO', '><' * 25)
    print('><' * 51, '\n')

    # VARIABLES AUXILIARES
    puntaje_jugador1 = puntaje_jugador2 = cantidad_rondas = rondas_puntajes_iguales = 0
    aciertosj1 = aciertosj2 = ganadorRonda1 = ganadorRonda2 = 0
    ganador = porcentajeJ1 = porcentajeJ2 = nombre_ganador_ronda = None
    ganador3rondas = 'Ninguno de los dos.'

    nombre_jugador_1 = input('>>>Ingrese el nombre del JUGADOR 1: ')
    nombre_jugador_2 = input('>>>Ingrese el nombre del JUGADOR 2: ')

    print('-' * 103, '\n')
    x = int(input('==>Ingrese el numero de puntaje que determina el fin del juego: '))
    print()

    # se manda a validar, atraves de una funcion, que el numero x sea mayor a 10
    SOPORTE_G110.validacion(x)
    while puntaje_jugador1 < x and puntaje_jugador2 < x:
        cantidad_rondas += 1
        print('_' * 103)
        print('|' * 40, 'TURNO DE JUGADOR N°1-->', nombre_jugador_1.upper(), '|' * 34)
        print('_' * 103)

        # comienza el lanzamiento atraves de una funcion
        a = SOPORTE_G110.lanzamiento()

        # se le pide al jugador que elija la paridad y se evalua a traves de una funcion
        paridadJ1 = SOPORTE_G110.paridad(a)

        print('-' * 103, )
        print('\t\t\t\tLANZAMIENTO EN CURSO...')
        print('-' * 103, '\n')

        # resultados del lanzamiento
        print('-->El lanzamiento del JUGADOR N°1', nombre_jugador_1.upper(), 'es:')
        print(' DADO-1:', a[0], '\n', 'DADO-2:', a[1], '\n', 'DADO-3:', a[2], '\n')
        print(paridadJ1[0], ':', paridadJ1[6], '=', paridadJ1[4], '\n',
              '-->Puntaje actual:', puntaje_jugador1 + paridadJ1[5])
        puntaje_jugador1 += paridadJ1[2]
        puntajeparcial1 = paridadJ1[2]
        print(paridadJ1[1])
        print('-->Puntaje de', nombre_jugador_1.upper(), ':', puntaje_jugador1)

        # se analiza la cantidad de veces que el jugador acerto su eleccion
        if paridadJ1[3]:
            aciertosj1 += 1

        # TURNO DE JUGADOR 2
        print('_' * 103)
        print('|' * 40, 'TURNO DE JUGADOR N°2-->', nombre_jugador_2.upper(), '|' * 34)
        print('_' * 103)
        # comienza el lanzamiento
        b = SOPORTE_G110.lanzamiento()

        # se le pide al jugador que elija la paridad y se evalua
        paridadJ2 = SOPORTE_G110.paridad(b)
        print('-' * 103)
        print('\t\t\t\t\tLANZAMIENTO EN CURSO...')
        print('-' * 103, '\n')
        print('->El lanzamiento del JUGADOR N°2', nombre_jugador_2.upper(), 'es:')
        print(' DADO-1:', b[0], '\n', 'DADO-2:', b[1], '\n', 'DADO-3:', b[2], '\n')
        print(paridadJ2[0], ':', paridadJ2[6], '=', paridadJ2[4], '\n',
              '-->Puntaje actual:', puntaje_jugador2 + paridadJ2[5])
        puntaje_jugador2 += paridadJ2[2]
        puntajeparcial2 = paridadJ2[2]
        print(paridadJ2[1])
        print('->Puntaje de', nombre_jugador_2.upper(), ':', puntaje_jugador2)

        # se manda a evaluar quien gano la ronda
        ganadorJugada = SOPORTE_G110.ganadorRonda(puntajeparcial1, puntajeparcial2)

        if ganadorJugada == 'empate':
            ganadorRonda1 = 0
            ganadorRonda2 = 0
            nombre_ganador_ronda = 'ninguno de los dos, hubo un empate en esta ronda.'
        elif ganadorJugada == puntajeparcial1:
            ganadorRonda1 += 1
            ganadorRonda2 = 0
            nombre_ganador_ronda = nombre_jugador_1.upper()

        elif ganadorJugada == puntajeparcial2:
            ganadorRonda2 += 1
            ganadorRonda1 = 0
            nombre_ganador_ronda = nombre_jugador_2.upper()

        # se evalua quien gano la ronda 3 veces seguidas:
        if ganadorRonda1 == 3:
            ganadorRonda1 = 0
            ganador3rondas = nombre_jugador_1
        if ganadorRonda2 == 3:
            ganadorRonda2 = 0
            ganador3rondas = nombre_jugador_2

        # se analiza la cantidad de veces que el jugador acerto su eleccion
        if paridadJ2[3]:
            aciertosj2 += 1

        if puntaje_jugador1 == puntaje_jugador2:
            rondas_puntajes_iguales += 1

        print('-' * 103)
        print('-' * 40, 'ACTUALIZACION DE PUNTAJES:', '-' * 35)
        print('-' * 103, '\n')

        print('-->Puntaje obtenido en esta ronda del JUGADOR N°1', nombre_jugador_1, ':', puntajeparcial1)
        print('-->Puntaje obtenido en esta ronda del JUGADOR N°2', nombre_jugador_2, ':', puntajeparcial2)
        print('-->Ganador de esta ronda es', nombre_ganador_ronda, 'con', ganadorJugada, 'puntos.')

        # puntaje de esta ronda de cada jugador.
        print('-->PUNTAJE DEL JUGADOR N°1', nombre_jugador_1.upper(), ':', puntaje_jugador1)
        print('-->PUNTAJE DEL JUGADOR N°2', nombre_jugador_2.upper(), ':', puntaje_jugador2)

        # Se definen los porcentajes de aciertos con respecto a la cantidad de rondas jugadas
        porcentajeJ1 = (aciertosj1 * 100) / cantidad_rondas
        porcentajeJ2 = (aciertosj2 * 100) / cantidad_rondas

    # se saca el promedio de los puntajes por ronda de cada jugador
    puntaje_promedio_1 = puntaje_jugador1 / cantidad_rondas
    puntaje_promedio_2 = puntaje_jugador2 / cantidad_rondas

    # SE IMPRIMEN LOS RESULTADOS DEL JUEGO
    print(':' * 103)
    print('-' * 40, 'DATOS DEL JUEGO:', '-' * 45)
    print(':' * 103, '\n')

    # se define el ganador del juego:
    # se pone la condicion que si empatan, se define mediante la cantidad de aciertos
    if puntaje_jugador1 == puntaje_jugador2 and puntaje_jugador1 > x:
        print('--Los jugadores terminaron con los mismos puntos, se define mediante los aciertos.')
        if porcentajeJ1 > porcentajeJ2:
            print('-->EL GANADOR POR CANTIDAD DE ACIERTOS ES:', nombre_jugador_1)
            print('-->Con un porcentaje de aciertos de:', porcentajeJ1.__round__(), '%')
        elif porcentajeJ2 > porcentajeJ1:
            print('-->EL GANADOR POR CANTIDAD DE ACIERTOS ES:', nombre_jugador_2)
            print('Con un porcentaje de aciertos de:', porcentajeJ2.__round__(), '%')
        elif porcentajeJ1 == porcentajeJ2:
            print('-->LOS JUGADORES EMPATARON EN PUNTOS Y ACIERTOS.')
            print('-->Con un porcentaje de aciertos de:', porcentajeJ1.__round__(), '%')
    elif puntaje_jugador1 >= x:
        print('-' * 103)
        print('|', '>' * 30, 'EL GANADOR ES EL JUGADOR N°1:', nombre_jugador_1.upper(), 'FELICIDADES', '<' * 23,
              '|')
        print('-' * 103, '\n\n')
        ganador = nombre_jugador_1.upper()
    elif puntaje_jugador2 >= x:
        print('-' * 103)
        print('|', '>' * 30, 'EL GANADOR ES EL JUGADOR N°2:', nombre_jugador_2.upper(), 'FELICIDADES', '<' * 23,
              '|')
        print('-' * 103, '\n\n')
        ganador = nombre_jugador_2.upper()

        # cantidad de rondas realizadas.
    print('-->Cantidad de jugadas:', cantidad_rondas)

    # jugadas con puntajes empatado.
    print('-->Jugadas con puntajes empatados:', rondas_puntajes_iguales)

    # puntaje promedio por ronda.
    print('-->El puntaje promedio por ronda del JUGADOR N°1', nombre_jugador_1, 'es:', puntaje_promedio_1)
    print('-->El puntaje promedio por ronda del JUGADOR N°2', nombre_jugador_2, 'es:', puntaje_promedio_2)

    # porcentaje de aciertos con respecto a la cantidad de jugadas.
    print('-->Porcentaje de aciertos del JUGADOR N°1', nombre_jugador_1, ':', porcentajeJ1.__round__(), '%')
    print('-->Porcentaje de aciertos del JUGADOR N°2', nombre_jugador_2, ':', porcentajeJ2.__round__(), '%')

    # se define, mediante una funcion,  que jugador tuvo mas aciertos:
    mas_aciertos = SOPORTE_G110.cantidadAciertos(porcentajeJ1, porcentajeJ2, nombre_jugador_1.upper(),
                                                 nombre_jugador_2.upper())

    # se evalua si el ganador es el que tuvo mas aciertos:
    if ganador == mas_aciertos:
        print('-->El ganador es el que tuvo mas porcentaje de aciertos')
    else:
        print('-->El ganador no es el que tuvo mas porcentaje de aciertos.')

    # se muestra si algun jugador logro ganar tres jugadas seguidas.
    print('-->Jugador que logro ganar 3 rondas consecutivas:', ganador3rondas)

    print('-' * 100)
    print('-' * 100)
    print('-' * 100)


# FUNCION GENERAL
def test():
    print('*' * 103)
    print('*' * 40, 'EL JUEGO DE DADOS 2.0', '*' * 40)
    print('*' * 103, '\n')
    print('-' * 103)
    menu = '------------------------------------------MENU DE OPCIONES---------------------------------------------\n' \
           '-------------------------------------------------------------------------------------------------------\n' \
           '1) COMENZAR EL JUEGO.\n' \
           '2) VER INSTRUCCIONES.\n' \
           '3) SALIR DEL JUEGO.\n'
    instrucciones = 'EL JUEGO DE DADOS 2.0:\n' \
                    'El juego esta diseñado para dos jugadores, los cuales deberan de ' \
                    'seguir los siguientes pasos:\n' \
                    '1) Ingresar sus nombres \n' \
                    '2) Deberan de cargar un numero el cual define el objetivo de puntos a alcanzar\n' \
                    '   que debe alcanzar cada jugador para ganar la partida.\n' \
                    '3)Una vez ingresado el numero el juego comenzara y cada jugador debera de apostar la paridad\n' \
                    ' DATOS:\n' \
                    '-->Si la suma de los tres dados COINCIDE con la paridad elegida \n' \
                    '   el jugador suma el valor del mayor dado que le halla tocado. \n' \
                    '-->Si TODOS los dados SON DE LA PARIDAD ELEGIDA el jugador duplica su puntaje.\n' \
                    '-->Si NO ACERTO EN SU APUESTA se le resta el menor de los dados que le halla tocado.\n' \
                    '\n' \
                    '-->El juego termina cuando algunos de los jugadores llegue al puntaje objetivo ingresado al ' \
                    'inicio del mismo.\n' \
                    '>>>>>>>>>>>>>>>>>>>>>>>ESTAN LISTOS PARA JUGAR?, BUENA SUERTE !<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<\n\n'
    print(menu)
    opcion = int(input('-->Ingrese la opcion que desee:'))
    while opcion != 3:
        if opcion == 1:
            # se da comienzo al juego
            juego()

        elif opcion == 2:
            print(instrucciones)

        # validacion de seguridad para que el usuario ingresa una de las opciones ofrecidas por el menu.
        elif opcion != 1 and opcion != 2:
            print('¡¡ERROR AL INGRESAR UNA OPCION!!, PORFAVOR INGRESE UNA OPCION CORRECTA')
        print(menu)
        opcion = int(input('-->Ingrese la opcion que desee:'))

    # CREDITOS

    print('~' * 103)
    print('~' * 24, 'Muchas gracias por haber visitado nuestro programa...', '~' * 24)
    print('~' * 103, '\n')
    print('---Autores:', _author_, '---')


test()
