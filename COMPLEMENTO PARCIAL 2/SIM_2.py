__author__ = 'Luna, Angel Nahuel'
"""
Parcial 1 [1k01/05/14] 2017
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo
en una variable de tipo cadena de caracteres. El texto finaliza con ‘.’ y se supone que el
usuario cargará el punto para indicar el final del texto, y que cada palabra de ese texto
está separada de las demás por un espacio en blanco. El programa debe:

1- Determinar la cantidad de palabras que terminaron en vocal. Por ejemplo, en el texto:
 “En el mar Dios me escucha.”, tiene 2 palabras terminadas en vocal.

2- El porcentaje de consonantes y el porcentaje de vocales en todo el texto (tener en cuenta
que puede haber otros caracteres): “La universidad es una etapa mas de la vida entre los 18 y
los 25 años.” Contiene 27 consonantes, 23 vocales y 54 caracteres en total.

3- Determinar qué palabra tuvo la mayor cantidad de consonantes del texto y mostrar su número de
orden entendiendo que la primera palabra tiene orden 1. Por ejemplo, en el texto: “Los mandriles
de Brasil son material de estudio.”, la palabra “mandriles” con 6 consonantes es la que más consonantes
tiene y su número de orden es 2.

4- Determinar la cantidad de palabras que comenzaron con primera letra de todo el texto y además incluyeron
“st”. Por ejemplo, en el texto: “En este parcial estamos evaluando lógica.”, encontramos 2 palabras que cumplen
la condición “este” y “estamos”.
"""


def Porcentaje(num, total):
    return (num * 100) / total


def menu():
    # variables:
    vocales = 'aeiouáéíóúAEIOUÁÉÍÓÚ'
    digitos = '0123456789'

    # Inicializacion de variables:
    car_anterior = primer_caracter = ' '
    pal_fin_vocales = 0
    cant_vocales = 0
    cant_consonantes = 0
    total_car = 0
    total_palabras = 0
    cant_conso_palabra = 0
    mayor_consonante = 0
    orden = 0
    cant_car_palabra = 0
    bandera4 = bandera41 = False
    palabrasST = 0

    texto = input('Ingrese un texto para analizar: ').lower()

    for i in texto:
        # dentro de la palabra.
        if i != ' ' and i != '.':
            total_car += 1
            cant_car_palabra += 1
            # punto 2.
            if i in vocales:
                cant_vocales += 1
            else:
                if not i in digitos:
                    cant_consonantes += 1
                    # punto 3
                    cant_conso_palabra += 1
            # punto 4.
            if total_car == 1:
                primer_caracter = i
            if cant_car_palabra == 1:
                if i == primer_caracter:
                    bandera4 = True
            if car_anterior == 's' and i == 't':
                bandera41 = True

        # por fuera de la palabra.
        else:
            total_palabras += 1
            # punto 1
            if car_anterior in vocales:
                pal_fin_vocales += 1
            if cant_conso_palabra > mayor_consonante:
                orden = total_palabras
                mayor_consonante = cant_conso_palabra

            # punto 4
            if bandera4 and bandera41:
                palabrasST += 1
                bandera4 = bandera41 = False
            # se reinicia el contador de consonantes por palabra.
            cant_conso_palabra = 0
            # se reinicia el contador de caracter por palabra
            cant_car_palabra = 0
        # guardamos el caracter anterior:
        car_anterior = i

    print('--->RESULTADOS:')
    print('--->Cantidad de palabras que finalizan con vocales: ', pal_fin_vocales)
    print('--->Porcentaje de vocales: ', Porcentaje(cant_vocales, total_car), '%')
    print('--->Porcentaje de consonantes: ', Porcentaje(cant_consonantes, total_car), '%')
    print('--->La palabra con mas consonantes esta en el orden ', orden, 'con un total de: ', mayor_consonante, 'consonantes.')
    print('--->Cantidad de palabras que cumplen con la condicion del punto 4: ', palabrasST)


if __name__ == '__main__':
    menu()
