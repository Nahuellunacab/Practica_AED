__author__ = 'Luna, Angel Nahuel.'
"""
Parcial 1 [1k06] 2017
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo en una variable de tipo
cadena de caracteres. El texto finaliza con ‘.’ y se supone que el usuario cargará el punto para indicar el final
del texto, y que cada palabra de ese texto está separada de las demás por un espacio en blanco. El programa debe:

a) Determinar la cantidad de palabras que incluyeron al menos 2 dígitos, por ejemplo, el texto: 
   “Argentina ganó 2 mundiales en 1978 y en 1986.” contiene 2 palabras con al menos 2 dígitos.
b) Determinar la cantidad de palabras que comienzan con “la”, por ejemplo, el texto: 
   “Las laderas de las montañas están labradas.” contiene 4 palabras que comienzan con “la”.
c) 
d) Determinar la cantidad de palabras que comenzaron con “ll” y además incluyeron alguna “v”. Por ejemplo, en el texto:
  “Las lluvias se llevaron los llantos.”, contiene 2 palabras que cumplen la condición.
"""


def menu():
    # Variables:
    digitos = '0123456789'

    # Inicializacion de variables:
    cantidad_digitos = 0
    palabras_2_digitos = 0
    cant_car_palabra = 0
    car_anterior = ' '
    cant_palabras_la = 0
    cant_palabras_ll = 0
    banderaLL = banderaV = False

    texto = input('Ingrese un texto para analizar: ').lower()

    for i in texto:
        # Dentro de la palabra.
        if i != ' ' and i != '.':
            cant_car_palabra += 1
            # Punto 1
            if i in digitos:
                cantidad_digitos += 1
            # Punto 2
            if cant_car_palabra == 2:
                if car_anterior == 'l' and i == 'a':
                    cant_palabras_la += 1
                # Punto 3
                if car_anterior == 'l' and i == 'l':
                    banderaLL = True
            if i == 'v':
                banderaV = True

        # Por fuera de la palabra.
        else:
            # punto 1
            if cantidad_digitos >= 2:
                palabras_2_digitos += 1
            cantidad_digitos = 0
            # Punto 2
            cant_car_palabra = 0
            # Punto 4
            if banderaLL and banderaV:
                cant_palabras_ll += 1
            banderaLL = banderaV = False
        # Se guarda el caracter anterior.
        car_anterior = i

    print('--->RESULTADOS:')
    print('--->Cantidad de palabras con al menos dos digitos: ', palabras_2_digitos)
    print('--->Cantidad de palabras que comienzan con la silaba la: ', cant_palabras_la)
    print('--->Cantidad de palabras que comienzan con ll y contienen una v: ', cant_palabras_ll)


if __name__ == '__main__':
    menu()
