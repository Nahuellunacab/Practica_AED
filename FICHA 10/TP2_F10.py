"""
Desarrollar un programa de Phyton que permita cargar por teclado un secuencia de números,
uno por uno. Siempre se supone que el usuario cargará un 0(cero) para indicar el final del
proceso de carga. El cero no debe considerarse un dato a procesar. El programa debe:

a) Determinar el porcentaje que cantidad de números pares representa en la cantidad total
   de números ingresados.

b) Determinar cuántos de los números ingresados tenían su último dígito igual a 4 o igual
   a 5.

c) Determinar el menor de los números ingresados que sean divisibles por 3.

d) Determinar si la secuencia estaba formada sólo por números menores o iguales que 7.

"""


def porcentaje(total, num):
    return (num * 100) / total


def test():
    # Variables auxiliares:
    total_num = 0
    # Punto 1
    cant_num_par = 0

    numero = int(input('ingrese una secuencia de numeros, finaliza con cero: '))

    while numero != 0:
        total_num += 1

        # Punto 1
        if numero % 2 == 0:
            cant_num_par += 1



    print('RESULTADOS:')
    print('--->Porcentaje de numeros pares en la secuencia: ', porcentaje(total_num, cant_num_par), '%')


if __name__ == '__main__':
    test()
