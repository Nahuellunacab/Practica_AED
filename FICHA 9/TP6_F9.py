# SECUENCIA "PE"
"""
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo en una variable
de tipo cadena de caracteres. Se supone que el usuario cargará un punto para indicar el final del texto,
y que cada palabra de ese texto está separada de las demás por un espacio en blanco. El programa debe:


a) Determinar cuántas palabras tienen 3, 5 o 7 letras.

b) Determinar la cantidad de palabras con más de tres letras, que tienen una vocal en la tercera letra.

c) Determinar el porcentaje de palabras que tienen sólo una o dos vocales sobre el total de palabras del texto.

d) Determinar la cantidad de palabras que contienen más de una vez la sílaba "pe".
"""

__author__ = 'Luna, Angel Nahuel'


def silabaPE(anterior, actual):
    bandera = False
    if anterior == 'p' and actual == 'e':
        bandera = True
    return bandera


def porcentaje(num, total):
    return (num * 100) / total


def palabras_vocales(vocales):
    bandera = False
    if vocales == 1 or vocales == 2:
        bandera = True
    return bandera


def terceraLetra(letras):
    bandera = False
    if letras > 3:
        bandera = True
    return bandera


def contador_Letras(letras):
    conteo = 0
    if letras == 3 or letras == 5 or letras == 7:
        conteo = 1
    return conteo


def test():
    # variables auxiliares:
    vocales = 'aeiouáéíóú'
    Cont_Letras_Palabras = palabras_total = 0
    palabras_357 = 0
    bandera3 = False
    puntoB = 0
    vocales_punto3 = palabras_con_vocales = 0
    letra_anterior = None
    palabras_con_PE = cont_PE = 0

    texto = input('Ingrese un texto para analizar: ')
    for i in texto:
        # Dentro de la palabra
        if i != ' ' and i != '.':
            # punto 1 y 2
            Cont_Letras_Palabras += 1
            if Cont_Letras_Palabras == 3:
                if i.lower() in vocales:
                    bandera3 = True
            # punto 3
            if i in vocales:
                vocales_punto3 += 1
            # punto 4
            if silabaPE(letra_anterior, i):
                cont_PE += 1
                if cont_PE == 2:
                    palabras_con_PE += 1
                    cont_PE = 0

        # fuera de la palabra
        else:
            palabras_total += 1
            # punto 1
            palabras_357 += contador_Letras(Cont_Letras_Palabras)

            # punto 2
            if terceraLetra(Cont_Letras_Palabras) and bandera3:
                puntoB += 1
            bandera3 = False

            # punto 3
            if palabras_vocales(vocales_punto3):
                palabras_con_vocales += 1

            # punto 4
            cont_PE = 0

            vocales_punto3 = 0
            Cont_Letras_Palabras = 0
        letra_anterior = i

    print('--->RESULTADOS:')
    print('--->Cantidad de palabras con 3, 5 o 7 letras: ', palabras_357)
    print('--->Cantidad de palabras con mas de tres letras y tercer letra vocal: ', puntoB)
    print('--->Porcentaje de palabras unicamente con 1 o 2 vocales: ',
          porcentaje(palabras_con_vocales, palabras_total).__round__(), '%')
    print('--->cantidad de palabras con mas de dos veces la silaba "PE":', palabras_con_PE)


if __name__ == '__main__':
    test()
