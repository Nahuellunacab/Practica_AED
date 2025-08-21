__Author__ = 'Luna, Angel Nahuel.'

"""
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo en una
variable de tipo cadena de caracteres. El texto finaliza con ‘.’ y se supone que el usuario cargará el punto
para indicar el final del texto, y que cada palabra de ese texto está separada de las demás por un espacio
en blanco. El programa debe:
1- Determinar el porcentaje de vocales, de consonantes y de dígitos en el total de caracteres del
   texto (3 porcentajes).
2- Determinar el promedio de letras por palabra de las palabras que tuvieron más vocales que
   consonantes. Por ejemplo, en el texto: “Si me esmero y apasiono, apruebo.”, las palabras
   “apasiono” y “apruebo” tienen más vocales que consonantes y su promedio de letras por palabra
   es 7.5.
3- Determinar el porcentaje de palabras que incluyeron la última letra de la palabra anterior en la
   segunda mitad de la palabra, por ejemplo, el texto: “Los mandriles en Brasil peligran su actual
   situación.” contiene 2 palabras con la última letra de la palabra anterior en la segunda mitad
   “mandriles” y “actual”.
4- Determinar la cantidad de palabras que comenzaron con “ll” y además incluyeron alguna “s”. Por
   ejemplo, en el texto: “Las lluvias se llevaron los llantos.”, contiene 2 palabras que cumplen la
   condición.
"""


# Funciones auxiliares:

def promedio(men, may):
    return may / men


def porcentaje(num, total):
    return (num * 100) / total


def menu():
    # Variables
    vocales = 'aeiouáéíóúAEIOUÁÉÍÓÚ'
    digitos = '0123456789'
    consonantes = 'bcdfghjklmnñpqrstvwxyz'
    # Inicializacion de variables
    cant_vocales = cant_conso = cant_digitos = 0
    total_caracteres = 0
    cant_consonantes2 = cant_vocales2 = 0
    total_palabras2 = 0
    cant_letras_palabra = 0
    cant_letras2 = 0
    ult_ant_letra = ' '

    texto = input('Ingrese un texto para ser analizado: ').lower()

    for i in texto:
        # Dentro de la palabra
        if i != ' ' and i != '.':
            total_caracteres += 1
            # Punto 1
            if i in vocales:
                cant_vocales += 1
                cant_vocales2 += 1  # Punto 2
            elif i in digitos:
                cant_digitos += 1
            elif i in consonantes:
                cant_conso += 1
                cant_consonantes2 += 1  # Punto 2
            # Punto 2
            if i in vocales or i in consonantes:
                cant_letras_palabra += 1
            # Punto 3
            if cant_letras_palabra == 1:
                if i == ult_ant_letra:
                    pass

        # Fuera de la palabra
        else:
            # Punto 2
            if cant_vocales2 > cant_consonantes2:
                cant_letras2 += cant_letras_palabra
                total_palabras2 += 1
            # Punto 3
            ult_ant_letra = i

            cant_vocales2 = cant_consonantes2 = cant_letras_palabra = 0
    print('--->RESULTADOS:')
    print('--->Porcentaje de vocales: ', porcentaje(cant_vocales, total_caracteres).__round__(), '%')
    print('--->Porcentaje de consonantes: ', porcentaje(cant_conso, total_caracteres).__round__(), '%')
    print('--->Porcentaje de digitos: ', porcentaje(cant_digitos, total_caracteres).__round__(), '%')
    print('--->Promedio de letras por palabras en palabras con mas vocales que consonantes: ',
          promedio(total_palabras2, cant_letras2))


if __name__ == '__main__':
    menu()
