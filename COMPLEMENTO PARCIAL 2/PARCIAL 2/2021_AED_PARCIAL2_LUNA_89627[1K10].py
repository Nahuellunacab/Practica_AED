__Author__ = 'Luna, Angel Nahuel.\nLegajo: 89627\nComision: 1K10'
"""
1) Determinar la cantidad de palabras que tienen dos o más vocales (minúsculas o mayúsculas) 
   y que contienen también una letra "m" (minúscula o mayúscula). Por ejemplo, en el texto 
   "Todos estamos muy esperanzados." hay 1 palabra que cumple con la condición ("estamos").
2) Determinar el porcentaje de palabras (con respecto al total de palabras de texto) que 
   tienen más dígitos que vocales (mayúsculas o minúsculas). Por ejemplo, en el texto 
   "Los códigos 312ABZ y YAA123 de autopartes tienen stock." hay 9 palabras y dos de ellas 
   cumplen la condición, por lo que el porcentaje pedido es: 22.22%.
3) Determinar cuántas palabras tienen una "c" (mayúscula o minúscula) entre las dos primeras 
   posiciones de la palabra y además contienen una "b" o una "d" (ambas en minúscula o en mayúscula) 
   en cualquier otra posición (pero no entre las dos primeras). Por ejemplo, en el texto "El club 
   está cerrado." hay 2 palabras que cumplen la condición  ("club" y "cerrado").
4) Determinar cuántas palabras del texto contienen la expresión "ta" 
   (con cualquiera de sus letras en minúscula o en mayúscula) dos o más veces en cualquier parte de 
   la palabra. Por ejemplo, en el texto "La tarta viene bien para la tarde." hay 1 palabra cumple con 
   la condición ("tarta"). La palabra "tarde" tiene la expresión "ta" pero solo una vez, y por lo 
   tanto no debe ser contada.
"""


def esDigito(caracter):
    Bandera = False
    if caracter in '0123456789':
        Bandera = True
    return Bandera


def esVocal(caracter):
    Bandera = False
    vocales = 'aeiouáéíóú'
    if caracter in vocales:
        Bandera = True
    return Bandera


def porcentaje(total, num):
    return (num * 100) / total


def test():
    print('-' * 60, 'PARCIAL N°2', '-' * 60, '\n')

    # Variables:

    total_caracteres = total_palabras = cant_caracteres_palabras = 0

    # Punto 1
    cant_vocales_palabra = 0
    banderaM = False
    cant_palabras_punto1 = 0

    # Punto 2
    cant_digitos_palabra = 0
    cant_palabras_punto2 = 0

    # Punto 3
    banderaC = banderaBD = False
    cant_palabras_punto3 = 0

    # Punto 4
    caracter_anterior = ' '
    banderaTA = False
    cant_veces_TA = 0
    cant_palabras_punto4 = 0

    texto = input('Ingrese un texto, que finalice con un punto, para ser evaluado: ')

    # Validacion de seguridad para que el usuario ingrese un texto correctamente.
    while texto[-1] != '.':
        texto = input('ERROR! Ingrese un texto que finalice con un punto: ')

    # Comienza el analisis de la cadena.
    for i in texto:

        # Dentro de la palabra:
        if i != ' ' and i != '.':
            total_caracteres += 1
            cant_caracteres_palabras += 1

            # Punto 1
            if esVocal(i.lower()):
                cant_vocales_palabra += 1
            if i.lower() == 'm':
                banderaM = True

            # Punto 2
            if esDigito(i):
                cant_digitos_palabra += 1

            # Punto 3
            if cant_caracteres_palabras == 1 or cant_caracteres_palabras == 2:
                if i.lower() == 'c':
                    banderaC = True
            else:
                if i.lower() == 'b' or i.lower() == 'd':
                    banderaBD = True

            # Punto 4
            if caracter_anterior.lower() == 't' and i.lower() == 'a':
                banderaTA = True
            if banderaTA:
                cant_veces_TA += 1
                banderaTA = False

        # Por fuera de la palabra:
        else:
            total_palabras += 1

            # Punto 1
            if banderaM and cant_vocales_palabra >= 2:
                cant_palabras_punto1 += 1
            cant_vocales_palabra = 0
            banderaM = False

            # Punto 2
            if cant_digitos_palabra > cant_vocales_palabra:
                cant_palabras_punto2 += 1
            cant_digitos_palabra = 0

            # Punto 3
            if banderaC and banderaBD:
                cant_palabras_punto3 += 1
            banderaC = banderaBD = False

            # Punto 4
            if cant_veces_TA >= 2:
                cant_palabras_punto4 += 1
            cant_veces_TA = 0

            # GENERALIDADES
            cant_caracteres_palabras = 0
        caracter_anterior = i

    print('--->RESULTADOS:')
    print('--->Cantidad de palabras que tienen dos o mas vocales y contienen una m: ', cant_palabras_punto1)
    print('--->Porcentaje de palabras que tienen mas digitos que vocales: ',
          porcentaje(total_palabras, cant_palabras_punto2), '%')
    print('--->Cantidad de palabras que tienen una "c" entre las dos primeras posiciones y una "b" o "d" en el resto '
          'de las posiciones: ', cant_palabras_punto3)
    print('--->Cantidad de palabras que tienen mas de dos veces la expresion "ta": ', cant_palabras_punto4)


if __name__ == '__main__':
    test()
    print('\n')
    print('-' * 64, 'FIN', '-' * 64)
    print('AUTOR DE ESTE PROGRAMA:')
    print(__Author__)
