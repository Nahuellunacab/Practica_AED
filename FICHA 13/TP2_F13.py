"""
                                ALUMNOS
Ingresar (o generar de manera aleatoria) los legajos de los n alumnos de un curso,
siendo n un valor que se carga por teclado, y almacenarlos en un arreglo unidimensional.
Se pide para ello:

    a - Ordenar el arreglo de menor a mayor. Mostrar por pantalla como quedó.

    b - Buscar en el arreglo el alumno con el legajo x, x se ingresa por teclado.
        Si existe mostrarlo, si no mostrar un mensaje de error.
"""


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
    n = int(input('Ingrese la cantidad de alumnos que se van a cargar: '))
    x = int(input('Ingrese el numero x que desee encontrar en el arreglo: '))
    legajos = []

    for r in range(n):
        leg = int(input('Ingrese el legajo del alumno: '))
        legajos.append(leg)

    print('RESULTADOS:')
    print('--->Vector ordenado: ', ordenVector(legajos))

    if busqueda(legajos, x) >= 0:
        print('El numero de legajo buscado ' + str(legajos[busqueda(legajos, x)]) + ' se encuentra en el vector.')
    else:
        print('Error, no se ha encontrado el numero' + str(legajos[busqueda(legajos, x)]) + ' en el vector')


if __name__ == '__main__':
    test()
