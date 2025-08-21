# SUCESION DE COLLATZ
__author__ = 'Luna, Angel Nahuel.'


def test():
    print('-' * 20, 'DESAFIO 2', '-' * 20)
    print('\n')
    promedio = None
    total = 0
    lista = []
    n = int(input('ingrese un numero para evaluarlo: '))
    a = n
    total += n
    lista.append(n)
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = (3 * n) + 1
        total += n
        lista.append(n)
        promedio = total / len(lista)
    print('RESULTADOS:')
    print('n = ', a)
    print('--->Orbita de ', a, '=', lista)
    print('--->Longitud de la orbita = ', len(lista))
    print('--->Promedio de valores de la orbita:', promedio)
    print('--->Mayor de todos los numeros de la orbita: ', max(lista))


if __name__ == '__main__':
    test()
    print('\n')
    print('-' * 20, 'FINISH', '-' * 20)
print('---AUTOR DE ESTE CODIGO:', __author__)
