"""
                        MAYORES AL PROMEDIO
Ingresar por teclado un arreglo unidimensional de números enteros de tamaño n,
siendo n una variable que se ingresa por teclado. Se pide:
    - Calcular el valor promedio entre los números ingresados en el vector.
    - Determinar la cantidad de números del vector que son mayores al promedio.
"""


def mayorPromedio(prom, vector):
    mayores = 0
    for i in vector:
        if i > prom:
            mayores += 1
    return mayores


def promedio(vector):
    longitud = len(vector)
    suma_elementos = 0
    for i in vector:
        suma_elementos += i
    return suma_elementos / longitud


def test():
    n = int(input('ingrese la longitud del arreglo: '))
    print('__--' * 100)
    v = []
    for i in range(n):
        valores = int(input('ingrese los valores del vector: '))
        v.append(valores)

    print('__--' * 100)
    print('RESULTADOS:')
    print('--->Promedio de todos los elementos del vector: ', promedio(v))
    print('--->Cantidad de numeros que son mayores al promedio: ', mayorPromedio(promedio(v), v))


if __name__ == '__main__':
    test()
