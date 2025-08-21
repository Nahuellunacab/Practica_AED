"""
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo en una variable
de tipo cadena de caracteres. El texto finaliza con ‘.’ y se supone que el usuario cargará el punto para
indicar el final del texto, y que cada palabra de ese texto está separada de las demás por un espacio en
blanco (las palabras en este caso pueden contener dígitos). El programa debe determinar:

1. Cantidad de palabras que contienen la expresión 'les', pero que la palabra no empiece con esa expresión.
2. La cantidad de letras de la palabra mas larga y su posicion en el texto
3. La cantidad de palabras que empiezan con 'l' y terminan con 'lo'
4. La cantidad de palabras que contienen a la primer letra de la primera palabra del texto entre la 3ra y 5ta letra (No se incluye a la
   primer palabra en el conteo en caso de que cumpla la condición).
"""

#funciones auxiliares
def es_vocal(car):
    vocales = "aeiouáéíóú"
    res = False

    if car.lower() in vocales:
        res = True

    return res

def es_consonante(car):
    letras = "abcdefghijklmnñopqrstuvwxyzáéíóú"
    res = False
    car = car.lower()
    if (car in letras) and (not es_vocal(car)):
        res = True

    return res

#funcion principal
def test():
    #ingresar
    cadena = input('Ingrese el texto (finaliza con punto): ')

    #validar la cadena

    #inicializar variables

    #variables generales
    clp = 0              #contador de cantidad de letras por palabra
    cp = 0              #contador de palabras
    car_a = ' '         #caracter anterior

    #opcionales


    #Punto 1

    #Punto 2

    #Punto 3

    #Punto 4

    #recorrer y analizar la cadena
    for car in cadena:
        #Estoy en la palabra
        if car != ' ' and car != '.':
            clp += 1
            #punto1

            #punto2

            #punto3

            #punto4

        else: #Estoy fuera de la palabra
            cp += 1             #incrementa la cantidad de palabras totales

            #punto1

            #punto2

            #punto3

            #punto4

            #reset o reinicializar las variables asociadas a las palabras
            clp = 0

        car_a = car

    #calculos auxiliares fuera del procesamiento (porcentajes, promedios, etc.)

    #Mostrar resultados

#invocacion funcion principal
if __name__ == '__main__':
    test()
