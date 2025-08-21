"""
                                ESTUDIO CLIMATOLOGICO
Como parte de un estudio climatológico, se desea un programa que permita obtener una serie
de estadísticas a partir de un conjunto de muestras de temperatura.

Se pide un programa que:

    - Ingrese n muestras de temperatura, donde cada muestra contiene la temperatura registrada,
      la región donde se registró la misma (1-20), y el día del mes en el que se registró la temperatura
    - Determinar el promedio general de temperatura
    - Dada una región, mostrar las temperaturas de la misma, ordenadas por dia, de menor a mayor
    - Dada una región, determinar si la temperatura de alguna muestra superó el valor x, ingresado por teclado.
    - Determinar la cantidad de muestras por region (20 contadores)
"""


def promedioVector(vector):
    suma = 0
    for i in vector:
        suma += i
    return suma / len(vector)


def test():
    n = int(input('Ingrese la cantidad de muestras de temperaturas qur va a ingresar: '))
    temperatura = []
    region = []
    dia = []

    for i in range(n):
        temperatura.append(int(input('Ingrese la temperatura: ')))
        region.append(int(input('Ingrese la region de dicha temperatura(1-20): ')))
        dia.append(int(input('Ingrese el dia del mes de dicha temperatura: ')))

    for i in range(n):
        print('Temperatura: ')
        print('valor: ', temperatura[i], '\tRegion: ', region[i], '\tdia: ', dia[i])

    print('--->El promedio de temperaturas es de: ', promedioVector(temperatura))


if __name__ == '__main__':
    test()
