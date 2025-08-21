"""
                                          CONCURSO DE BAILE
Desarrollar un programa que permita procesar el puntaje obtenido por una pareja de bailarines en un concurso de TV.
Para ello, generar un vector de 7 elementos, representando a los miembros del jurado. Por cada celda, generar un
valor aleatorio entre -1 y 10 (inclusive) indicando la puntuación recibida.

A continuación, informar:

    - Los tres mejores puntajes recibidos.
    - Si algún jurado los calificó con un puntaje x ingresado por teclado. En caso afirmativo, mostrar las notas
      mayores a esa que recibieron.
    - La diferencia entre el mayor y el menor puntaje.
    - El puntaje total obtenido. Si es menor a 20, indicar que quedan descalificados. En caso contrario, informar
      como puntaje final el promedio de los puntos obtenidos, excluyendo los extremos.
"""
import random


def promedioFinal(vector):
    longitud = len(vector) - 2
    sumaInterior = suma(vector) - vector[0] - vector[-1]
    return sumaInterior // longitud


def suma(vector):
    sum_elementos = 0
    for i in vector:
        sum_elementos += i
    return sum_elementos


def busqueda(v, x):
    izq, der = 0, len(v) - 1
    while izq <= der:
        c = (izq + der) // 2
        if x == v[c]:
            return c
        if x < v[c]:
            der = c - 1
        else:
            izq = c + 1
    return -1


def ordenVector(v):
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i] > v[j]:
                v[i], v[j] = v[j], v[i]
    return v


def test():
    x = int(input('ingrese el puntaje que se alertara si aparece en la eleccion de los jurados: '))
    notas = []
    vectorMayX = []
    for i in range(7):
        notas.append(random.randint(-1, 10))

    print('LAS NOTAS OBTENIDAS FUERON\n', notas)
    # Se ordena el vector
    notas = ordenVector(notas)
    # Se busca atraves de una funcion si aparecio la nota x que fue ingresada por el usuario previamente.
    aparicion = busqueda(notas, x)
    print('--->Las tres notas mas altas fueron:', notas[-1], notas[-2], notas[-3])

    if aparicion >= 0:
        print('--->El numero ' + str(x) + ' si aparecio en las calificaciones de los jurados.')
        for i in notas:
            if i > x:
                vectorMayX.append(i)
        print('---->Las notas mayores a ese numero son:', vectorMayX)
    else:
        print('--->No aparecio el numero ' + str(x) + ' en las votaciones de los jurados.')

    # Hacemos la diferencia de la nota mas baja con la mas alta.
    print('--->La diferencia entre la nota mas alta y la mas baja es: ', notas[-1] - notas[0])

    # Calculamos el total de todo el puntaje.
    puntaje_total = suma(notas)
    print('--->El puntaje total obtenido fue de: ', puntaje_total)

    if puntaje_total < 20:
        print('---->El puntaje obtenido es menor a 20, por lo tanto quedan descalificados.')
    else:
        print('---->Felicitaciones, superaron la suma de 20 puntos.')
        print('----->Su puntaje final es de: ', promedioFinal(notas))


if __name__ == '__main__':
    test()
