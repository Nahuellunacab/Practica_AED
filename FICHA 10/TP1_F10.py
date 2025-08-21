"""
            SILABA "DE" EN LA PRIMERA MITAD

Desarrollar un programa en Python que permita cargar por teclado un texto completo.
Siempre se supone que el usuario cargará un punto para indicar el final del texto,
y que cada palabra de ese texto está separada de las demás por un espacio en blanco.
El programa debe:

a) Determinar cuántas palabras tenían al menos un caracter que era en realidad un
   dígito (un caracter entre '0' y '9').

b) Determinar cuántas palabras tenían 3 o menos letras, cuántas tenían 4 y hasta 6
   letras, y cuántas tenían más de 6 letras.

c) Determinar la longitud de la palabra más larga del texto.

d) Determinar cuántas palabras contuvieron la expresión "de", pero en la primera
   mitad de la palabra.
"""


def test():
    # Variables auxiliares:
    cont_palabras = 0
    caracter_anterior = ''
    # Punto 1
    digitos = '0123456789'
    banderaDigito = False
    cant_palabras_digitos = 0
    # Punto 2
    cant_letras_palabra = 0
    cant_palabras_3 = 0
    cant_palabras_46 = 0
    cant_palabras_7mas = 0
    # Punto 3
    longitud_palabra = 0
    # Punto 4
    cant_palabras_DE = 0
    bandera_DE = False
    posicion_DE = 0



    texto = input('ingrese un texto para ser analizado que finalize con un punto: ').lower()
    # se realiza un ciclo de seguridad para que el usuario ingrese correctamente el texto:
    while texto[-1] != '.':
        texto = input('ingrese un texto para ser analizado que finalize con un punto: ')

    for i in texto:

        # estamos dentro de la palabra
        if i != ' ' and i != '.':

            # Punto 1
            # se evalua si el caracter es un digito.
            if i in digitos:
                banderaDigito = True

            # Punto 2
            cant_letras_palabra += 1


            # punto 4
            if caracter_anterior == 'd' and i == 'e':
                bandera_DE = True
                posicion_DE = cant_letras_palabra


        # estamos fuera de la palabra
        else:
            cont_palabras += 1
            # Punto 1
            if banderaDigito:
                cant_palabras_digitos += 1
                banderaDigito = False

            # Punto 2
            if cant_letras_palabra <= 3:
                cant_palabras_3 += 1
            if 4 <= cant_letras_palabra <= 6:
                cant_palabras_46 += 1
            if cant_letras_palabra > 6:
                cant_palabras_7mas += 1

            # punto 3
            if longitud_palabra < cant_letras_palabra:
                longitud_palabra = cant_letras_palabra

            # Punto 4
            if bandera_DE:
                if (cant_letras_palabra / 2) >= posicion_DE:
                    cant_palabras_DE += 1
                bandera_DE = False

            posicion_DE = 0
            cant_letras_palabra = 0
        caracter_anterior = i

    print('RESULTADOS:')
    print('--->Cantidad de palabras que tienen al menos un digito: ', cant_palabras_digitos)
    print('--->Cantidad de palabras que tienen 3 o menos letras: ', cant_palabras_3)
    print('--->Cantidad de palabras que tienen entre 4 a 6 letras: ', cant_palabras_46)
    print('--->Cantidad de palabras que tienen mas de 6 letras: ', cant_palabras_7mas)
    print('--->Longitud de la palabra mas larga del texto: ', longitud_palabra)
    print('--->Cantidad de palabras que contienen la silaba "DE" antes de la mitad de la misma: ', cant_palabras_DE)



if __name__ == '__main__':
    test()
