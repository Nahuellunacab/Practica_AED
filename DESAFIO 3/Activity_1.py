import math


def frecuencia(v, x):
    cont = 0
    for i in v:
        if i == x:
            cont += 1
    return cont


def busquedaSecuencial(v, x):
    for i in range(len(v)):
        if x == v[i]:
            return i
    return -1


def vector_unknown_range(n):
    """Crea un arreglo con n valores fijos en rango desconocido.

    Calcula n valores fijos (no aleatorios). En principio,
    se desconoce en qué rango de valores están esos números.
    Retorna el arreglo creado.

    :param n: Cantidad de elementos a almacenar en el arreglo.
    :return: el arreglo creado con los n valores fijos.
    """
    if n <= 0:
        return None

    v = []
    for i in range(1, n + 1):
        x = int(math.fabs(math.sin(i)) * math.sqrt(n))
        v.append(x)

    return v


def principal():
    num = []
    cont = []
    arreglo = vector_unknown_range(300000)

    for i in arreglo:
        if busquedaSecuencial(num, i) != (-1):
            cont[busquedaSecuencial(num, i)] += 1
        else:
            num.append(i)
            cont.append(1)
    print('tamaño de num:', len(num))
    numero = max(cont)
    posicion_max = busquedaSecuencial(cont, numero)
    print('Numero que mas aparecio: ', num[posicion_max])
    frecuenciaa = frecuencia(arreglo, num[posicion_max])
    print('Frecuencia: ', frecuenciaa)


if __name__ == '__main__':
    principal()
