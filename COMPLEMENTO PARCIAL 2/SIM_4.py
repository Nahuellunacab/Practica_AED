__Author__ = 'Luna, Angel Nahuel.'
"""
Parcial 2 [1k03] 2018
Se pide desarrollar un programa en Python que permita cargar por teclado un texto completo
en una variable de tipo cadena de caracteres.  

El texto finaliza con ‘.’ y se supone que el usuario cargará el punto para indicar el final 
del texto, y que cada palabra de ese texto está separada de las demás por un espacio en blanco. 
El programa debe:

a) Determinar cuántas palabras tenían más de cuatro letras y contend al menos una "n". Por ejemplo, 
   en el texto: “La universidad es una etapa más en el camino.”, hay 2 palabras que cumplen la condición 
   ("universidad" y "camino"). 
b) Determinar el promedio de letras por palabra entre las que comenzaban con "t". Por ejemplo, en el texto: 
   “Ahora tenemos otra tarea.”, hay 2 palabras que comienzan con "t" ("tenemos" y "tarea") y suman un total 
   de 12 letras, por lo que el promedio pedido es p = 12 / 2= 6 letras por palabra. 

c) Determinar cuántas palabras contenían una "a" y también una "s", pero no contenían una "e". Por ejemplo, 
   en el texto: "Ahora estamos en octavos de final del mundial.", hay una palabra que cumple la condición ("octavos"). 
   La palabra "estamos" tiene una "a" y una "s", pero no cuenta porque tiene también una "e". 

d) Determinar cuántas palabras contenían al menos una vez la expresión "re" pero terminaban con la letra "o". 
   Por ejemplo, en el texto: "El registro de goles ha revelado que el réferi se equivoca.". hay dos palabras que 
   cumplen la condición ("registro" y "revelado"). La palabra "réferi" tiene la expresión "re", pero no cumple porque 
   no termina en "o". 
"""


def promedio(unidad, total):
    if total != 0 and unidad != 0:
        return unidad / total
    else:
        return 'none'


def menu():
    # Variables:

    # Inicializacion de variables:
    cant_caracter_palabra = 0
    banderaN = banderaT = False
    cant_palabrasN = 0
    palabrasT = letrasT = 0
    banderaA = banderaS = False
    banderaE = True
    palabraAS = 0
    car_anterior = ' '
    banderaRE = False
    palabrasRE = 0

    texto = input('Ingrese un texto para analizar: ').lower()

    for i in texto:
        # Dentro de la palabra:
        if i != ' ' and i != '.':
            cant_caracter_palabra += 1
            # Punto 1
            if i == 'n':
                banderaN = True
            # Punto 2
            if cant_caracter_palabra == 1:
                if i == 't':
                    banderaT = True
            # Punto 3
            if i == 'a':
                banderaA = True
            if i == 's':
                banderaS = True
            if i == 'e':
                banderaE = False
            # Punto 4
            if cant_caracter_palabra == 2:
                if car_anterior == 'r' and i == 'e':
                    banderaRE = True

        # Por fuera de la palabra:
        else:
            # Punto 1
            if banderaN and cant_caracter_palabra > 4:
                cant_palabrasN += 1
            # Punto 2
            if banderaT:
                letrasT += cant_caracter_palabra
                palabrasT += 1

            # Punto 3
            if banderaA and banderaS and banderaE:
                palabraAS += 1
            if banderaRE and car_anterior == 'o':
                palabrasRE += 1
            banderaA = banderaS = False
            banderaE = True
            banderaN = banderaT = False
            cant_caracter_palabra = 0
            banderaRE = False
        car_anterior = i

    print('--->RESULTADOS:')
    print('--->Cantidad de palabras con mas de 4 letras y que contienen una n: ', cant_palabrasN)
    print('--->Promedio de letras en las palabras que empiezan con L: ', promedio(letrasT, palabrasT))
    print('--->Cantidad de palabras que contienen una a, una s y no una e: ', palabraAS)
    print('--->Cantidad de palabras que comienzan con RE y terminan con o: ', palabrasRE)


if __name__ == '__main__':
    menu()
