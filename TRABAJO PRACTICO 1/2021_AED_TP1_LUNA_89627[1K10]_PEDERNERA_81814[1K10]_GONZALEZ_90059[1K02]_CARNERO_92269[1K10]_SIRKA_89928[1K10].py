# TRABAJO PRACTICO N°1,GRUPO N°G582

import random

# TRABAJO PRACTICO N°1

print('-' * 100)
print('-' * 37, 'EL JUEGO DE DOS O TRES', '-' * 39)
print('-' * 100)

# se pide que se cargue los nombres de los jugadores
jugador1 = input('->JUGADOR N°1 INGRESE SU NOMBRE:')
jugador2 = input('->JUGADOR N°2 INGRESE SU NOMBRE:')

# se ingresa los valores de random a los dados de la primera ronda
dado1 = random.randint(1, 6)
dado2 = random.randint(1, 6)
dado3 = random.randint(1, 6)
dade1 = random.randint(1, 6)
dade2 = random.randint(1, 6)
dade3 = random.randint(1, 6)

# se declaran las variables de acumulacion
puntaje1 = 0
puntaje2 = 0

# se inicia la primera ronda con jugador 1

print('*' * 100)
print('*' * 38, 'INICIA LA PRIMER RONDA', '*' * 38)
print('*' * 100, '\n')
print('*Turno del Jugador N°1: ', jugador1)
print('->Se lanzaron los dados y sus numeros son:\n >DADO 1:', dado1, '\n >DADO 2:', dado2, '\n >DADO 3:', dado3)

# si los 3 dados dan iguales suma 6 puntos
if dado1 == dado2 and dado2 == dado3:
    puntaje1 += 6
    print('Los tres dados lanzados son iguales suma', puntaje1, 'PUNTOS')


# si dos dados dan igual y uno no ,se plantean las siguientes condiciones
else:
    if dado1 == dado2 and dado2 != dado3:
        ds = random.randint(1, 6)
        print('>Se vuelve a lanzar el dado N°3')
        # vuelve a tirar el dado desigual
        if dado1 == dado2 and dado2 == ds:
            puntaje1 += 6
            print('->Tiro de dado desigual:', ds, 'el dado dio un numero igual a los demas')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', 'Dado1:', dado1, '\n', 'Dado 2:', dado2,
                  '\n',
                  'Dado N°3 lanzado nuevamente:', ds)
            print('->El puntaje obtenido es de:', puntaje1, 'PUNTOS')

        else:
            puntaje1 += 3
            print('->Tiro de dado desigual:', ds, '\nEl dado volvio a ser desigual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado N°1:', dado1, '\n',
                  'Dado N°2:', dado2, '\n', 'Dado N°3 lanzado nuevamente:', ds)
            print('->El puntaje obtenido es de :', puntaje1, 'PUNTOS')  # parte b

    if dado1 != dado2 and dado2 == dado3:
        ds = random.randint(1, 6)
        print('->Se vuelve a Lanzar el dado N°1')
        # vuelve a tirar el dado desigual
        if ds == dado2 and dado2 == dado3:
            puntaje1 += 6
            print('->Tiro de dado desigual:', ds, 'el dado dio un numero igual a los demas')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado lanzado nuevamente N°1:', ds,
                  '\n',
                  'Dado 2:', dado2, '\n', 'Dado 3:', dado3)
            print('->El puntaje obtenido es de:', puntaje1, 'PUNTOS')

        else:
            puntaje1 += 3
            print('->Tiro de dado desigual:', ds, '\nEl dado volvio a ser desigual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado lanzado nuevamente N°1:', ds,
                  '\n', 'Dado N°2:', dado2, '\n', 'Dado N°3:', dado3)
            print('->El puntos obtenidos es de:', puntaje1, 'PUNTOS')  # parte b

    if dado1 == dado3 and dado1 != dado2:
        ds = random.randint(1, 6)
        print('->Se vuelve a lanzar el dado N°2')
        # vuelve a tirar el dado desigual
        if dado1 == ds and ds == dado3:
            puntaje1 += 6
            print('->Tiro de dado desigual:', ds, 'el dado dio igual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado1:', dado1, '\n',
                  'Dado lanzado nuevamente N°2:', ds, '\n', 'Dado3', dado3)
            print('->El puntaje obtenido es de :', puntaje1, 'PUNTOS')

        else:
            puntaje1 += 3
            print('->Tiro del dado desigual:', ds, '\nEl dado volvio a ser desigual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado1:', dado1, '\n',
                  'Dado lanzado nuevamente N°2:', ds, '\n', 'Dado N°3:', dado3)
            print('->El puntaje obtenido es de:', puntaje1)  # parte b
    # si todos los dados dan diferente, suma 0 puntos
    elif dado1 != dado2 and dado2 != dado3:  # dados diferentes
        puntaje1 = 0
        print('|Los Tres dados dieron numeros distintos|')
        print('>El puntaje obtenido es de :', puntaje1, 'PUNTOS')  # si todos los dados dan diferentes
print('_' * 100)

# TURNO JUGADOR 2
print('*Turno del Jugador N°2:', jugador2)
print('-->Se lanzaron los dados y sus numeros son:''\n>DADO 1:', dade1, '\n>DADO 2:', dade2, '\n>DADO 3:', dade3)
# si los 3 dados dan iguales suma 6 puntos
if dade1 == dade2 and dade2 == dade3:
    puntaje2 += 6
    print('Los tres dados lanzados son iguales suma:', puntaje2, 'PUNTOS')
# si dos dados dan igual y uno no se plantean las siguientes condiciones
else:
    if dade1 == dade2 and dade2 != dade3:
        dt = random.randint(1, 6)
        print('->Se vuelve a lanzar el dado N°3')
        # vuelve a tirar el dado desigual
        if dade1 == dade2 and dade2 == dt:
            puntaje2 += 6
            print('->Tiro de dado desigual:', dt, 'el dado dio igual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado N°1:', dade1, '\n',
                  'Dado N°2:', dade2, '\n', 'Dado lanzado nuevamente N°3', dt)
            print('->El puntaje obtenido es de:', puntaje2)

        else:
            puntaje2 += 3
            print('->Tiro del dado desigual:', dt, '\n|El dado volvio a ser desigual|')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado N°1:', dade1, '\n',
                  'Dado N°2:', dade2, '\n', 'Dado lanzado nuevamente N°3:', dt)
            print('->El puntaje obtenidos es de:', puntaje2)

    if dade1 != dade2 and dade2 == dade3:
        dt = random.randint(1, 6)
        print('->Se vuelve a lanzar el dado N°1')
        # vuelve a tirar el dado desigual
        if dt == dade2 and dade2 == dade3:
            puntaje2 += 6
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado lanzado nuevamente N°1:', dt,
                  '\n', 'Dado N°2:', dade2, '\n', 'Dado N°3:', dade3)
            print('->Tiro de dado desigual:', dt, 'el dado dio igual')
            print('->El puntaje obtenido es de:', puntaje2, 'PUNTOS')

        else:
            puntaje2 += 3
            print('->Tiro de dado desigual:', dt, '\nEl dado volvio a ser desigual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado lanzado nuevamente N°1:', dt,
                  '\n',
                  'Dado N°2:', dade2, '\n', 'Dado N°3', dade3)
            print('->El puntaje obtenido es de:', puntaje2)

    if dade1 == dade3 and dade3 != dade2:
        dt = random.randint(1, 6)
        print('->Se vuelve a lanzar el dado N°2')
        # vuelve a tirar el dado desigual
        if dade1 == dt and dt == dade3:
            puntaje2 += 6
            print('->Tiro de dado desigual:', dt, 'el dado dio igual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado N°1:', dade1, '\n',
                  'Dado lanzado nuevamente N°2:', dt, '\n', 'Dado N°3:', dade3)
            print('->El puntaje obtenido es de:', puntaje2, 'PUNTOS')

        else:
            puntaje2 += 3
            print('->Tiro de dado desigual:', dt, '\nEl dado volvio a ser desigual')
            print('->Numeros de los dados mas el que se lanzo nuevamente:', '\n', 'Dado 1:', dade1, '\n',
                  'Dado lanzado nuevamente N°2:', dt, '\n', 'Dado N°3', dt)
            print('->El puntaje obtenidos:', puntaje2, 'PUNTOS')

    # si todos los dados dan diferente, suma 0 puntos
    elif dade1 != dade2 and dade2 != dade3:
        puntaje2 = 0
        print('|Los Tres dados dieron numeros distintos|')
        print('->El puntaje obtenido es de:', puntaje2, 'PUNTOS')  # si todos los dados dan diferentes
print('-' * 100)

# resultado ronda 1
print('\t' * 7, '*|RESULTADOS DE LA PRIMER RONDA:|*')
print('->Puntaje del J1', jugador1, ':', puntaje1, '\n->Puntaje del J2', jugador2, ':', puntaje2)
print('_' * 100, '\n')

# SE DECLARAN NUEVOS VALORES A LOS DADOS DE LA RONDA 2

DADO1 = random.randint(1, 6)
DADO2 = random.randint(1, 6)
DADO3 = random.randint(1, 6)

# le damos valor a un acumulador
mayor = 0
menor = 0
# INICIA LA SEGUNDA RONDA
print('*' * 100)
print('*' * 37, 'INICIA LA SEGUNDA RONDA', '*' * 38)
print('*' * 100, '\n')
print('|INICIO|\n->Se le solicita al Jugador N°1', jugador1,
      'Que escriba la paridad a la cual va a apostar en su proximo tiro')
print('+' * 100)
print('*PAR:Un número par es un número entero que es divisible entre dos')
print('*IMPAR:Cualquier numero que no puede ser dividido exactamente por 2')
print('+' * 100, '\n')
print('->Ingrese el numero 1 si eligio IMPAR')
print('->Ingrese el numero 2 si eligio PAR', '\n')
print('ATENCION: tenga en cuenta que si ingresa otro numero, perdera su turno. ', '\n')

# se le pide al jugador que ingrese la paridad a elegir
eleccion1 = int(input('-->INGRESE LA PARIDAD A LA QUE QUIERA APOSTAR:'))
# se imprime un mensaje con la paridad elegida
if eleccion1 == 1:
    print(jugador1, 'aposto impar')
elif eleccion1 == 2:
    print(jugador1, 'aposto par')
# opciones de paridad
opcionP = 2
opcionI = 1
# condicion que si no ingresa par o impar tira un error
if eleccion1 != 1 and eleccion1 != 2:
    print('!ERROR AL INGRESAR SU ELECCION, HA PERDIDO SU TURNO¡')
else:
    print('->Se lanzaron los dados y sus numeros son:\n >DADO 1:', DADO1, '\n >DADO 2:', DADO2, '\n >DADO 3:', DADO3)

    # se establece la condicion de numero par e impar
    suma_dados = DADO1 + DADO2 + DADO3
    resto_dados = suma_dados % 2  # se saca el resto de la division
    if resto_dados == 0:
        paridad = opcionP
        print('-->La suma de los tres dados da:', suma_dados, 'y es PAR')
    else:
        paridad = opcionI
        print('-->La suma de los tres dados da:', suma_dados, ' y es IMPAR')

    # se da la condicion si la paridad elegida coincide con el numero de los dados
    if eleccion1 == paridad:
        print('///!ENHORABUENA HAS ACERTADO,EXCELENTE TRABAJO¡///')
        # se define que dado es el mayor
        if DADO1 > DADO2 and DADO1 > DADO3:
            mayor = DADO1
        elif DADO2 > DADO1 and DADO2 > DADO3:
            mayor = DADO2
        elif DADO3 > DADO1 and DADO3 > DADO2:
            mayor = DADO3
        else:
            if DADO1 == DADO2 and DADO1 > DADO3:
                mayor = DADO1
            elif DADO1 == DADO3 and DADO1 > DADO2:
                mayor = DADO1
            elif DADO3 == DADO2 and DADO3 > DADO1:
                mayor = DADO3
            elif DADO1 == DADO2 and DADO1 == DADO3:
                mayor = DADO1

        puntaje1 = puntaje1 + mayor
        print('*Se le sumara el dado con mayor numero (', mayor, ') a su puntaje')
        print('*Su puntaje actual es de :', puntaje1, 'PUNTOS')

    # sino coincide la paridad
    else:
        print('====HA FALLADO EN SU ELECCION DE PARIDAD, LO SENTIMOS!====')
        # se define que dado es el menor
        if DADO1 < DADO2 and DADO1 < DADO3:
            menor = DADO1
        elif DADO2 < DADO1 and DADO2 < DADO3:
            menor = DADO2
        elif DADO3 < DADO2 and DADO3 < DADO1:
            menor = DADO3
        else:
            if DADO1 == DADO2 and DADO1 < DADO3:
                menor = DADO1
            elif DADO1 == DADO3 and DADO1 < DADO2:
                menor = DADO1
            elif DADO2 == DADO3 and DADO3 < DADO1:
                menor = DADO3
            elif DADO2 == DADO1 and DADO1 == DADO3:
                menor = DADO1
        print('*Se le restara el dado con MENOR número (', menor, ')a su puntaje')

        puntaje1 = puntaje1 - menor

    RESTO1 = DADO1 % 2
    RESTO2 = DADO2 % 2
    RESTO3 = DADO3 % 2

    if RESTO1 == 0:
        paridad1 = opcionP
    else:
        paridad1 = opcionI
    if RESTO2 == 0:
        paridad2 = opcionP
    else:
        paridad2 = opcionI
    if RESTO3 == 0:
        paridad3 = opcionP
    else:
        paridad3 = opcionI

    # ahora se hace el ultimo punto de la ronda 2

    if eleccion1 == paridad1 and eleccion1 == paridad2 and eleccion1 == paridad3:
        puntaje1 = puntaje1 * 2
        print('|TODOS LOS NUMEROS DE LOS DADOS COINCIDEN CON LA PARIDAD ELEGIDA, EL JUGADOR DUPLICA SUS PUNTOS|')

    else:
        print("|TODOS LOS DADOS NO HAN COINCIDIDO CON LA PARIDAD ELEGIDA,POR LO TANTO SU PUNTAJE SE MANTIENE IGUAL|")

    print('->Su puntaje es de:', puntaje1, 'PUNTOS')

print('-' * 100)

# turno de jugador 2

# SE DECLARAN NUEVOS VALORES A LOS DADOS DE LA RONDA 2 PARA EL JUGADOR 2

DADE1 = random.randint(1, 6)
DADE2 = random.randint(1, 6)
DADE3 = random.randint(1, 6)

mayor2 = 0
menor2 = 0

print('|INICIO|\n->Se le solicita al Jugador N°2', jugador2,
      'Que escriba la paridad a la cual va a apostar en su proximo tiro')
print('+' * 100)
print('*PAR:Un número par es un número entero que es divisible entre dos')
print('*IMPAR:Cualquier numero que no puede ser dividido exactamente por 2')
print('+' * 100, '\n')
print('->Ingrese el numero 1 si eligio IMPAR')
print('->Ingrese el numero 2 si eligio PAR')
print('ATENCION: tenga en cuenta que si ingresa otro numero, perdera su turno. ', '\n')
# se le solicita al jugador 2 que seleccione su paridad
eleccion2 = int(input('-->INGRESE LA PARIDAD A LA QUE QUIERA APOSTAR:'))
# se imprime un mensaje de la paridad elegida
if eleccion2 == 1:
    print(jugador2, 'aposto impar')
elif eleccion2 == 2:
    print(jugador2, 'aposto par')

# condicion que si no ingresa par o impar tira un error
if eleccion2 != 2 and eleccion2 != 1:
    print('ERROR AL INGRESAR SU ELECCION, HA PERDIDO SU TURNO')
else:
    print('->Se lanzaron los dados y sus numeros son:\n >DADO 1:', DADE1, '\n >DADO 2:', DADE2, '\n >DADO 3:', DADE3)

    # se establece la condicion de numero par e impar
    suma_dados2 = DADE1 + DADE2 + DADE3
    resto_dados2 = suma_dados2 % 2  # se saca el resto de la division

    if resto_dados2 == 0:
        paridad2 = opcionP
        print('->La suma de los tres dados da:', suma_dados2, 'y es PAR')
    else:
        paridad2 = opcionI
        print('->La suma de los tres dados da:', suma_dados2, 'y es IMPAR')

    # se da la condicion si la paridad elegida coincide con el numero de los dados
    if paridad2 == eleccion2:
        print('//////!ENHORABUENA HAS ACERTADO,EXCELENTE TRABAJO¡//////')
        # se define que dado es el mayor
        if DADE1 > DADE2 and DADE1 > DADE3:
            mayor2 = DADE1
        elif DADE2 > DADE1 and DADE2 > DADE3:
            mayor2 = DADE2
        elif DADE3 > DADE2 and DADE3 > DADE1:
            mayor2 = DADE3
        else:
            if DADE1 == DADE2 and DADE1 > DADE3:
                mayor2 = DADE1
            elif DADE1 == DADE3 and DADE1 > DADE2:
                mayor2 = DADE1
            elif DADE3 == DADE2 and DADE3 > DADE1:
                mayor2 = DADE3
            elif DADE1 == DADE2 and DADE1 == DADE3:
                mayor2 = DADE1
        puntaje2 = puntaje2 + mayor2
        print('*Se le sumara el dado con mayor numero (', mayor2, ') a su puntaje')
        print('->Su puntaje actual es de:', puntaje2, 'PUNTOS')

    # ahora lo que se hace es ver si los tres dados fueron de la paridad elegida

    # sino coincide la paridad
    else:
        print('====HA FALLADO EN SU ELECCION DE PARIDAD, LO SENTIMOS!====')
        # se define que dado es el menor
        if DADE1 < DADE2 and DADE1 < DADE3:
            menor2 = DADE1
        elif DADE2 < DADE1 and DADE2 < DADE3:
            menor2 = DADE2
        elif DADE3 < DADE1 and DADE3 < DADE2:
            menor2 = DADE3
        else:
            if DADE1 == DADE2 and DADE1 < DADE3:
                menor2 = DADE1
            elif DADE1 == DADE3 and DADE1 < DADE2:
                menor2 = DADE1
            elif DADE2 == DADE3 and DADE3 < DADE1:
                menor2 = DADE3
            elif DADE2 == DADE1 and DADE1 == DADE3:
                menor2 = DADE1

        print('*Se le restara el dado con el menor número (', menor2, ')a su puntaje')
        # sigue sumando el contador
        puntaje2 = puntaje2 - menor2

    # el punto c de la ronda dos, si todos los dados dan la paridad elegida se duplican los puntos

    RESTO11 = DADE1 % 2
    RESTO22 = DADE2 % 2
    RESTO33 = DADE3 % 2

    if RESTO11 == 0:
        paridad11 = opcionP
    else:
        paridad11 = opcionI
    if RESTO22 == 0:
        paridad22 = opcionP
    else:
        paridad22 = opcionI
    if RESTO33 == 0:
        paridad33 = opcionP
    else:
        paridad33 = opcionI

    # ahora se hace el ultimo punto de la ronda 2

    if eleccion2 == paridad11 and eleccion2 == paridad22 and eleccion2 == paridad33:
        puntaje2 = puntaje2 * 2
        print('|TODOS LOS NUMEROS DE LOS DADOS COINCIDEN CON LA PARIDAD SELECCIONADA, EL JUGADOR DUPLICA SUS PUNTOS|')

    else:
        print(
            '|TODOS LOS DADOS NO HAN COINCIDIDO CON LA PARIDAD SELECCIONADA,POR LO TANTO SU PUNTAJE SE MANTIENE IGUAL|')

    print('->Su puntaje es de:', puntaje2, 'PUNTOS')

    # RESULTADOS DEL JUEGO
print('*' * 100)
print('*' * 25, 'RESULTADOS FINALES DEL JUEGO DE DOS O TRES', '*' * 31)
print('*' * 100, '\n')
print('-' * 100)

print('>Puntos del J1 ', jugador1, ':', puntaje1, '\n>Puntos del J2', jugador2, ':', puntaje2)
print('-' * 100, '\n')
if puntaje1 < puntaje2:
    ganador = jugador2
    print(':' * 100, '\n')
    print('\t' * 5, 'EL GANADOR ES:', ganador, 'BIEN HECHO JUGARDOR 2')
    print(':' * 100, '\n')
elif puntaje1 > puntaje2:
    ganador = jugador1
    print(':' * 100, '\n')
    print('\t' * 5, 'EL GANADOR ES:', ganador, 'BIEN HECHO JUGARDOR 1')
    print(':' * 100, '\n')

else:
    print('=' * 100)
    print('\t' * 5, 'LOS DOS JUGADORES EMPATARON')
    print('=' * 100)
