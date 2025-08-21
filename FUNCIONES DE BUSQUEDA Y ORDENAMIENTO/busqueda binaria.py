vec = [1, 4, 7, 8, 9, 10, 12, 18, 22, 24, 25, 33, 34, 37, 40]
x = 7


def busqueda_BinariaID(vec, x):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if x == vec[c]:
            return c
        if x < vec[c]:
            der = c - 1
        else:
            izq = c + 1
    return - 1


busqueda_BinariaID(vec, x)
