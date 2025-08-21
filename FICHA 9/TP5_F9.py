"""
Desarrollar un programa de Python que permita cargar por teclado un secuencia de números, uno por uno.
Siempre se supone que el usuario cargará un 0(cero) para indicar el final del proceso de carga. El cero
no debe considerarse un dato a procesar. El programa debe:

a) Determinar cuantos números se encuentran en el rango definido por 2 números p y q previamente ingresados
 (validar que los números que definen el rango son mayores a cero)

b) Determinar la cantidad de veces que se ingresaron 2 números contiguos pares.

c) Determinar la cantidad de números que son múltiplos del primer numero de la secuencia

d) Determinar el porcentaje que representa la cantidad del primer punto sobre el total de números de la
 secuencia
"""


def porcentaje(num, total):
    return (num * 100) / total


def contiguosPares(num, anterior):
    bandera = False
    if num % 2 == 0 and anterior % 2 == 0:
        bandera = True
    return bandera


def conteoIntervalo(number, men, may):
    conteo = 0
    if men < number < may:
        conteo = 1
    return conteo


def test():
    # variables auxiliares:
    NumIntervalo = 0
    NumAnterior = 1
    Contiguos = 0
    totalNumeros = primero = multiplosPrimero = 0

    p = int(input('ingrese el numero P:'))
    q = int(input('ingrese el numero Q:'))
    secuencia = int(input('Ingrese la secuencia de numeros:'))
    while secuencia != 0:
        # punto 1
        NumIntervalo += conteoIntervalo(secuencia, p, q)

        # punto 2
        if contiguosPares(secuencia, NumAnterior):
            Contiguos += 1

        # punto 3
        totalNumeros += 1
        if totalNumeros == 1:
            primero = secuencia
        else:
            if secuencia % primero == 0:
                multiplosPrimero += 1

        NumAnterior = secuencia

        secuencia = int(input('Ingrese la secuencia de numeros:'))

    print('--->RESULTADOS:')
    print('--->Numeros entre', p, 'y', q, ':', NumIntervalo)
    print('--->Cantidad de veces de numeros contiguos pares: ', Contiguos)
    print('--->Cantidad de numeros multiplos del primero: ', multiplosPrimero)
    print('--->Porcentaje del primer punto: ', porcentaje(NumIntervalo, totalNumeros), '%')


if __name__ == '__main__':
    test()
