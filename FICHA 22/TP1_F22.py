"""
                                            Quini 6
Desarrollar un programa que permita generar el extracto del sorteo del Quini 6.
El programa debe tener las siguientes opciones:

1) Cargar sorteo: cargar por teclado los 6 números sorteados. Los valores posibles
   van del 0 al 36, ambos inclusive (validar). Grabarlos el archivo extracto.dat,
   ordenados de forma ascendente.

2) Consultar: mostrar el contenido del archivo extracto.dat.
"""


def mostrar_datos():
    m = open('extracto.dat', 'r')
    todo = m.read()
    print('Numeros que salieron sorteados:')
    print(todo)
    m.close()


def validacion():
    n = int(input('Cargue el numero que salio sorteado(0-36): '))
    while n < 0 or n > 36:
        print('Error, el numero debe estar comprendido entre 0 y 36 ')
        n = int(input('Cargue el numero que salio sorteado(0-36): '))
    return n


def carga_datos():
    m = open('extracto.dat', 'w')
    for i in range(6):
        n = validacion()
        m.write(str(n) + '\t')

    m.close()


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\tSORTEO DEL QUINI 6\n')
    menu = '1 - Cargar datos de numeros sorteados.\n' \
           '2 - Mostrar Numero que salieron sorteados.\n' \
           '3 - SALIR.\n'
    eleccion = 0
    while eleccion != 3:
        print('~' * 100)
        print(menu)
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        if eleccion == 3:
            break
        elif eleccion == 1:
            carga_datos()
        elif eleccion == 2:
            mostrar_datos()
        else:
            print('El numero que ingreso no pertenece a ninguna opcion por favor ingrese su opcion nuevamente.')


if __name__ == '__main__':
    principal()
