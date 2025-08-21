from random import randint


# DADO CON MENOR NUMERO
def menorDados(dados):
    menor = nombreMenor = None
    if dados[0] < dados[1] and dados[0] < dados[2]:
        menor = dados[0]
        nombreMenor = 'DADO-1'
    elif dados[1] < dados[0] and dados[1] < dados[2]:
        menor = dados[1]
        nombreMenor = 'DADO-2'
    elif dados[2] < dados[0] and dados[2] < dados[1]:
        menor = dados[2]
        nombreMenor = 'DADO-3'
    elif dados[0] == dados[1] and dados[0] < dados[2]:
        menor = dados[0]
        nombreMenor = 'DADO-1 o DADO-2'
    elif dados[0] == dados[2] and dados[0] < dados[1]:
        menor = dados[0]
        nombreMenor = 'DADO-1 o DADO-3'
    elif dados[1] == dados[2] and dados[1] < dados[0]:
        menor = dados[1]
        nombreMenor = 'DADO-2 o DADO-3'
    elif dados[0] == dados[1] and dados[0] == dados[2]:
        menor = dados[0]
        nombreMenor = 'Los tres dados son iguales por lo tanto cualquiera'
    return menor, nombreMenor


# DADO CON MAYOR NUMERO
def mayorDados(dados):
    mayor = 0
    mayorNombre = None
    if dados[0] > dados[1] and dados[0] > dados[2]:
        mayor = dados[0]
        mayorNombre = 'DADO-1'
    elif dados[1] > dados[0] and dados[1] > dados[2]:
        mayor = dados[1]
        mayorNombre = 'DADO-2'
    elif dados[2] > dados[0] and dados[2] > dados[1]:
        mayor = dados[2]
        mayorNombre = 'DADO-3'
    elif dados[0] == dados[1] and dados[0] > dados[2]:
        mayor = dados[0]
        mayorNombre = 'DADO-1 o DADO-2'
    elif dados[0] == dados[2] and dados[0] > dados[1]:
        mayor = dados[0]
        mayorNombre = 'DADO-1 o DADO-3'
    elif dados[1] == dados[2] and dados[1] > dados[0]:
        mayor = dados[1]
        mayorNombre = 'DADO-2 o DADO-3'
    elif dados[0] == dados[1] and dados[0] == dados[2]:
        mayor = dados[0]
        mayorNombre = 'Los tres dados son iguales por lo tanto cualquiera'
    return mayor, mayorNombre


# comentario para la correccion
""" Sabemos de la existencia de la funcion max y min pero decidimos crear nuestra propia funcion
para analizar cual es el mayor y el menor de los dados de los dados
 """


# VALIDACION DEL NUMERO DE LIMITANTE
def validacion(number):
    """" validacion del  numero que determina
     el fin del juego debe ser mayor a 10.
     """
    while number <= 10:
        print('¡¡ERROR!!,El numero ingresado debe de ser mayor a 10.')
        number = int(input('Porfavor ingrese nuevamente el numero: '))


# LANZAMIENTO DE DADOS
def lanzamiento():
    dado1 = dado2 = dado3 = None
    for i in range(3):
        tiro = randint(1, 6)
        if i == 1:
            dado1 = tiro
        elif i == 2:
            dado2 = tiro
        else:
            dado3 = tiro
    return dado1, dado2, dado3


# DEFINIMOS LA PARIDAD
def paridad(dados):
    # VARIABLES AUXILIARES
    puntaje = puntaje2 = 0
    resultado = dadoSUMADO = resultado2 = nameMayMen = None
    bandera = False
    par = 'par', 'p', 'pa', 'PAR', 'P', 'Par'
    impar = 'impar', 'i', 'imp', 'IMPAR', 'Impar'
    # se suman los tres dados que estan contenidos en la variable "dados"
    suma_dados = dados[0] + dados[1] + dados[2]

    # se pide la paridad apostada al usuario
    eleccion = input('-->Ingrese la paridad que desea elegir: ')

    # se pone un ciclo para que el usuario ingrese bien la paridad y no pierda su turno
    while eleccion.lower() not in par and eleccion.lower() not in impar:
        print('ERROR AL INGRESAR LA PARIDAD, PORFAVOR VUELVA A INGRESAR NUEVAMENTE.')
        eleccion = input('-->Ingrese la paridad que desea elegir: ')

    # se pone la condicion si el usuario apuesta por par
    if eleccion.lower() in par:
        print('-->SU ELECCION FUE PAR.')
        if (suma_dados % 2) == 0:
            resultado = '-->¡¡EXCELENTE!!,Ha acertado en su elección se le sumara el dado con mayor numero'
            puntaje += mayorDados(dados)[0]
            bandera = True
            dadoSUMADO = mayorDados(dados)[0]
            nameMayMen = mayorDados(dados)[1]

            if dados[0] % 2 == 0 and dados[1] % 2 == 0 and dados[2] % 2 == 0:
                resultado2 = '-->Todos los dados coinciden con la paridad elegida\n' \
                             '>>>Se duplica el puntaje sumado.'
                puntaje2 = puntaje * 2
            else:
                resultado2 = '-->Todos los dados no coincidieron con la paridad elegida\n' \
                             '>>>Se mantiene su puntaje igual.'
                puntaje2 = puntaje
        else:
            resultado = '-->¡Lo siento!, no ha acertado en su eleccion de paridad\n ' \
                        '>>>Se le restara el dado con menor numero'
            resultado2 = '--> Como no acerto la paridad de la suma de los dados, tampoco acerto la paridad de cada\n' \
                         '    dado.\n '
            puntaje -= menorDados(dados)[0]
            dadoSUMADO = menorDados(dados)[0]
            nameMayMen = menorDados(dados)[1]
            puntaje2 = puntaje

    # se pone la condicion si el usuario apuesta por impar
    elif eleccion.lower() in impar:
        print('-->SU ELECCION FUE IMPAR.')
        if (suma_dados % 2) != 0:
            resultado = '-->¡¡EXCELENTE!!, Ha acertado en su elección se le suma el dado con mayor numero'
            puntaje += mayorDados(dados)[0]
            bandera = True
            dadoSUMADO = mayorDados(dados)[0]
            nameMayMen = mayorDados(dados)[1]
            if dados[0] % 2 != 0 and dados[1] % 2 != 0 and dados[2] % 2 != 0:
                resultado2 = '-->Todos los dados coinciden con la paridad elegida\n' \
                             '-->Se duplica el puntaje sumado.'
                puntaje2 = puntaje * 2
            else:
                resultado2 = '-->Todos los dados no coincidieron con la paridad elegida,\n' \
                             '-->Mantiene su puntaje igual.'
                puntaje2 = puntaje
        elif (suma_dados % 2) == 0:
            resultado = '---¡Lo Siento!, No ha acertado en su elección de paridad \n' \
                        '-->Se le restara el dado con menor numero'
            resultado2 = '--> Como no acerto la paridad de la suma de los dados, tampoco acerto la paridad de cada\n' \
                         '    dado.\n '
            puntaje -= menorDados(dados)[0]
            dadoSUMADO = menorDados(dados)[0]
            nameMayMen = menorDados(dados)[1]
            puntaje2 = puntaje

    """ AYUDA PARA LA CORRECCION.
    Se retornan los siguientes valores:
        resultado = texto resultado de la apuesta del usuario de par o impar con respecto a la suma de los dados
        resultado2 = texto resultado con respecto si todos los dados son de la paridad apostada.
        puntaje2 =  puntaje obtenido por el jugador en la apuesta de la suma de dados y a la paridad de cada dado.
        bandera = valor booleano que nos sirve para determinar si el usuario acerto su apuesta.
        dadoSUMADO = nos sirve para saber que dado modifica al puntaje del usuario.
        puntaje = es el puntaje parcial del jugador antes de evaluarse si todos los dados son de la paridad apostada.
        nameMay = nombre del dado que se le suma.
        nameMen = nombre del dado que se le resta."""
    return resultado, resultado2, puntaje2, bandera, dadoSUMADO, puntaje, nameMayMen


# GANADOR CON MAYOR PUNTAJE
def ganadorRonda(puntaje1, puntaje2):
    if puntaje1 > puntaje2:
        ganador = puntaje1
    elif puntaje2 > puntaje1:
        ganador = puntaje2
    else:
        ganador = 'empate'
    return ganador


# QUIEN TUVO MAS ACIERTOS
def cantidadAciertos(aciertos1, aciertos2, nombre1, nombre2):
    mas_aciertos = None
    if aciertos1 > aciertos2:
        mas_aciertos = nombre1
    elif aciertos2 > aciertos1:
        mas_aciertos = nombre2
    return mas_aciertos
