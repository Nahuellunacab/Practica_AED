"""
                        ORDENAR Y BUSCAR
Se pide un programa que cargue n elementos numéricos aleatorios entre
1 y 100 inclusive (pueden existir duplicados). A partir de ese arreglo:

    - Ordenarlo de forma ascendente y mostrarlo
    - Buscar un elemento x dentro del arreglo (x se ingresa por teclado).
      Si no existe, informarlo. Si existe, determinar cuántos valores impares
      mayores a x se encontraron en el arreglo.
"""
import random


def busquedaBinaria(vector, x):
    izq, der = 0, len(vector) - 1
    while izq <= der:
        c = (izq + der) // 2
        if x == vector[c]:
            return c
        if x < vector[c]:
            der = c - 1
        else:
            izq = c + 1
    return - 1


def test():
    n = int(input('Cargue la cantidad de elementos que va a tener el vector: '))
    x = int(input('Ingrese el numero que se va a buscar dentro del vector: '))

    v = []
    for t in range(n):
        v.append(random.randint(0, 100))

    l = len(v)
    for i in range(l - 1):
        for j in range(i + 1, l):
            if v[i] > v[j]:
                v[i], v[j] = v[j], v[i]

    # busqueda binaria

    print('RESULTADOS:')
    print('Vector ordenado:', v)
    print('posicion en el que se encuentra el numero buscado: ', busquedaBinaria(v, x) + 1)


if __name__ == '__main__':
    test()
