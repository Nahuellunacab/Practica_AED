"""
                        MAYORES CON EL MISMO INDICE
Cargar por teclado dos vectores de tamaño n y, a partir de ellos, generar un tercer
vector que contenga, para cada componente, el mayor valor entre las componentes
homólogas (mismo índice) de los otros dos vectores.

Por ejemplo, si se cargan los siguientes vectores a y b:

a = [3, 4, 6]

b = [8, 5, 1]

El resultado sería:

c = [8, 5, 6]
"""


def vecResultado(vector1, vector2):
    longitud = len(vector1)
    resultado = []
    for i in range(longitud):
        if vector1[i] >= vector2[i]:
            resultado.append(vector1[i])
        else:
            resultado.append(vector2[i])
    return resultado


def cargaDatos(longitud):
    v = []
    for i in range(longitud):
        valores = int(input('Ingrese el valor que desee agregar al vector: '))
        v.append(valores)
    return v


def validacion(n):
    while n <= 0:
        print('Error, ingrese la longitud de los vectores')
        n = int(input('Longitud: '))
    return n


def test():
    n = int(input('Ingrese el numero de longitud de los vectores: '))
    n_validado = validacion(n)
    print('Vector 1:')
    vec_A = cargaDatos(n_validado)
    print('Vector 2:')
    vec_B = cargaDatos(n_validado)

    vec_R = vecResultado(vec_A, vec_B)
    print('+' * 100)
    print('Los vectores cargados son:\n', vec_A, '\n\n', vec_B)
    print('----------------------------\n', vec_R)


if __name__ == '__main__':
    test()
