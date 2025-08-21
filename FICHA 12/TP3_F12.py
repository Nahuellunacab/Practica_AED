"""
                    BUSQUEDA DE PRIMOS
Desarrollar un programa que permita generar un arreglo de n elementos, a partir del arreglo:
    - Generar un segundo vector con todos aquellos números primos
    - Determinar el promedio del vector generado en el punto 1
"""


def promedioVector(vector):
    suma_elementos = 0
    for i in vector:
        suma_elementos += i
    return suma_elementos / len(vector)


def numeroPrimo(vector):
    arreglo_primos = []
    for i in vector:
        if i % 2 != 0:
            arreglo_primos.append(i)
    return arreglo_primos


def validacionDeN(n):
    while n <= 0:
        print('ERROR, el vector no puede ser vacio')
        n = int(input('Ingrese la cantidad de elementos que desee que contenga el areglo:'))
    return n


def test():
    n = int(input('Ingrese la cantidad de elementos que desee que contenga el areglo: '))
    n_validado = validacionDeN(n)
    arreglo = []
    print('_-_-' * 100)
    for i in range(n_validado):
        elementos = int(input('Ingrese los numeros que forman parte del arreglo: '))
        arreglo.append(elementos)

    print('RESULTADOS:')
    print('--->Arreglo original:', arreglo)
    print('--->Arreglo con numeros primos: ', numeroPrimo(arreglo))
    print('--->Promedio de elementos en el vector de numeros primos: ', promedioVector(numeroPrimo(arreglo)))


if __name__ == '__main__':
    test()
