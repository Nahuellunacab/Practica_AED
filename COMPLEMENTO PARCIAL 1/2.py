# OTRO EJERCICIO TIPO PARCIAL
_author_ = 'Luna, Angel Nahuel. 89627'

menu = 'MENU DE OPCIONES\n' \
       '---------------------------------\n' \
       '1- Procesar secuencia de numeros.\n' \
       '2- Procesar toneladas de granos de arena en 3 provincias\n' \
       '3- SALIR\n' \
       'ingrese su opcion: '
opcion = 0
while opcion != 3:
    opcion = int(input(menu))
    if opcion == 1:
        numero = int(input('ingrese una serie de numeros, la carga finaliza cuando ingrese el numero 0:'))
        numeros_15_25 = 0
        numeros_pares = 0
        conteo_15_25 = 0
        while numero != 0:
            if 15 <= numero <= 25:
                numeros_15_25 += 1
                conteo_15_25 += numero
            if numero % 2 == 0:
                numeros_pares += 1
            numero = int(input('ingrese una serie de numeros, la carga finaliza cuando ingrese el numero 0:'))
        promedio_15_25 = conteo_15_25 / numeros_15_25
        print('total de numeros entre 15 y 25:', numeros_15_25)
        print('acumulado de numeros entre 15 y 25:', conteo_15_25)
        print('promedio de acumulado de numeros entre 15 y 25:', promedio_15_25)
        print('la cantidad de numeros pares es:', numeros_pares)
    if opcion == 2:
        provincia1 = int(input('ingrese la cantidad de toneladas de granos de la primera provincia:'))
        provincia2 = int(input('ingrese la cantidad de toneladas de granos de la segunda provincia:'))
        provincia3 = int(input('ingrese la cantidad de toneladas de granos de la tercera provincia:'))
        total_producido = provincia1 + provincia2 + provincia3
        promedio_granos = total_producido / 3
        print('promedio de granos producidos:', promedio_granos.__round__())
        if provincia1 != provincia2 and provincia1 != provincia3 and provincia2 != provincia3:
            if provincia1 > promedio_granos:
                print('la provincia 1 produjo mas que el promedio general.', '(', provincia1, ')')
            elif provincia2 > promedio_granos:
                print('la provincia 2 produjo mas que el promedio general.', '(', provincia2, ')')
            elif provincia3 > promedio_granos:
                print('la provincia 3 produjo mas que el promedio general.', '(', provincia3, ')')
            else:
                print('ninguna provincia produjo mas granos que el promedio-')
        elif provincia1 == provincia2 and provincia1 != provincia3:
            if provincia1 > promedio_granos:
                print('las provincias 1 y 2 produjeron mas que el promedio general.', '(', provincia1, ')')

        elif provincia1 == provincia3 and provincia1 != provincia2:
            if provincia1 > promedio_granos:
                print('las provincias 1 y 3 produjeron mas que el promedio general.', '(', provincia1, ')')
        elif provincia2 == provincia3 and provincia2 != provincia1:
            if provincia2 > promedio_granos:
                print('las provincias 2 y 3 produjeron mas que el promedio general.', '(', provincia3, ')')
        else:
            print('ninguna provincia supero el promedio de produccion.')
    print('-' * 1000)
print('GRACIAS POR SU VISITA AL PROGRAMA, VUELVA PRONTO')
print('Autor:', _author_)
