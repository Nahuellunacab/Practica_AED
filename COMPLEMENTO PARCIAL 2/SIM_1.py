__author__ = 'Luna '


def principal():
    text = input('ingrese un texto para analizar: ').lower()
    contador_letras_general = palabras_ultima_letra = letras_palabra = 0
    palabra1 = True
    tercera_letra = letra_anterior = None
    palabras = letrasConVocales = 0
    vocales = 'aeiouáéíóú'
    vocales5ta = False

    for i in text:
        if i != ' ' and i != '.':
            letras_palabra += 1
            contador_letras_general += 1
            if contador_letras_general == 3 and palabra1:
                tercera_letra = i
            if letras_palabra >= 5:
                vocales5ta = True




        elif i == ' ' or i == '.':
            palabras += 1
            palabra1 = False
            if not palabra1 and letra_anterior == tercera_letra and palabras != 1:
                palabras_ultima_letra += 1
            if vocales5ta:
                letrasConVocales += 1
            letras_palabra = 0
            vocales5ta = False
        letra_anterior = i
    print('--->Palabras que finalizan con la tercera letra de la primera: ', palabras_ultima_letra)
    print('--->Palabras con vocales despues de la mitad de sus letras: ', letrasConVocales)


if __name__ == '__main__':
    principal()
