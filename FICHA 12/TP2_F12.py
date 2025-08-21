"""
                            ULTIMO Y PRIMERO
Desarrollar un programa que permita cargar por teclado un vector de n elementos y luego:
    - Informe cuántas veces se repite en el vector el último número ingresado
    - Genere un nuevo vector, conteniendo sólo los elementos menores al primer valor ingresado.
"""


def vecMenor(vector, primer_elemento):
    v_menor = []
    for i in vector:
        if i < primer_elemento:
            v_menor.append(i)
    return v_menor


def repeticion(vector, ultimo_elemento):
    conteo = 0
    for i in vector:
        if i == ultimo_elemento:
            conteo += 1
    return conteo - 1


def test():
    n = int(input('ingrese la cantidad de elementos que desee que tenga el vector: '))
    v = []
    for i in range(n):
        elementos = int(input('ingrese los elementos que quiere que esten en el vector: '))
        v.append(elementos)
    ultimo = v[-1]
    primero = v[0]

    print('RESULTADOS:')
    print('--->Elementos del vector: ', v)
    print('--->Cantidad de veces que se repitio el ultimo numero ingresado:', repeticion(v, ultimo))
    print('--->Vector con elementos que son menores al ingresado primero: ', vecMenor(v, primero))


if __name__ == '__main__':
    test()
