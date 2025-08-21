# MENU DE OPCIONES Y VALIDACION
# autor: Luna, Angel Nahuel 89627
import random

menu = 'MENU DE OPCIONES:\n' \
       '1- ingresar numeros y calcular el promedio(finaliza con -1):\n' \
       '2- Generar n valores aleatorios entre -100 y 100, y determinar la cantidad de negativos y positivos\n' \
       '3- cargar la nota de un alumno para ver si esta aprobado o no\n'
print(menu)
opcion = int(input('ingrese la opcion que desee:'))

i = 0

while i == 0:
    if opcion != 1 and opcion != 2 and opcion != 3:
        print('ERROR, VUELVA A CARGAR UNA OPCION CORRECTA.')
    if opcion == 1:
        sumatoria_num = 0
        total_num = 0
        print('ingrese una serie de numeros naturales,y al finalizar ingrese -1 y se le entregara '
              'el promedio de todos los numeros cargados')
        n = int(input('ingrese un numero(la carga finaliza con -1): '))
        while n != -1:
            total_num += 1
            sumatoria_num += n
            n = int(input('ingrese un numero(la carga finaliza con -1): '))
        promedio_num = sumatoria_num / total_num
        print('el promedio de los numeros ingresados es:', promedio_num)
    if opcion == 2:
        numeros_positivos = 0
        numeros_negativos = 0
        N = int(input('ingrese la cantidad de numeros que deseea generar aleatoriamente:'))
        for y in range(N):
            numero = random.randint(-101, 101)
            print(numero)
            if numero >= 0:
                numeros_positivos += 1
            if numero < 0:
                numeros_negativos += 1
        print('cantidad de numeros positivos:', numeros_positivos, '\n '
                                                                   'cantidad de numeros negativos:', numeros_negativos)
    if opcion == 3:
        nota = int(input('cargue la nota del alumno:'))
        if nota >= 4:
            print('EL ALUMNO APROBO ! ')
        else:
            print('EL ALUMNO DESAPROBO !')
        if 0 > nota > 10:
            print('error al ingresar la calificacion, ingrese nuevamente')
    print('-'*1000)
    print(menu)
    opcion = int(input('ingrese la opcion que desee:'))
