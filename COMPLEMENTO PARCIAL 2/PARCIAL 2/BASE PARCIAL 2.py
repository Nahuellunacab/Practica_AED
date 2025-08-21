"""
    Enunciado
"""

#funciones auxiliares

#funcion principal
def test():
    #ingresar y validar la cadena
    cadena = input('Ingrese el texto (finaliza con punto): ')

    #inicializar variables

    #variables generales
    cl = 0              #contador de cantidad de letras por palabra
    cp = 0              #contador de palabras
    car_a = ' '         #caracter anterior

    #opcionales
    letras = "abcdefghijklmnñopqrstuvwxyzáéíóú"
    vocales = "aeiouáéíóú"
    digitos = "0123456789"


    #Punto 1

    #Punto 2

    #Punto 3

    #Punto 4

    #recorrer y analizar la cadena
    for car in cadena:
        #Estoy en la palabra
        if car != ' ' and car != '.':
            cl += 1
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
            cl = 0

        car_a = car

    #calculos auxiliares fuera del procesamiento (porcentajes, promedios, etc.)

    #Mostrar resultados


#invocacion funcion principal
if __name__ == '__main__':
    test()
