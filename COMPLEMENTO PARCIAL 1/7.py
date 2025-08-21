_author_ = 'Luna, Angel Nahuel\n Legajo: 89627\n Comision: 1k10'
"""" consigna """
menu = 'MENU DE OPCIONES:\n' \
       '----------------------------------\n' \
       '1) ingresar un numero y cartas de baraja española..\n' \
       '2) evaluacion de un numero ingresado.\n' \
       '3) SALIR.\n'
opcion1 = ''
opcion2 = 'ingrese un numero, se le validara si esta entre 1 y 9.\n' \
          'luego ingrese una secuencia de numeros, la carga finaliza con 0. y se le determinara\n' \
          'el promedio de los numeros de la secuencia que son multiplos del primer numero ingresado,\n' \
          'ademas el promedio de todos los numeros ingresados.\'' \
          'por ultimo se le informara si el promedio de los multiplos es mayor o no al promedio general'
opcion = 1
while opcion != 3:
    print(menu)
    opcion = int(input('ingrese la opcion que desee ejecutar: '))
    if opcion == 1:
        # variables auxiliares:

        pass
    if opcion == 2:
        # variables auxiliares:
        cantidad_num_multiplos = 0
        total_num_multiplos = 0
        promedio_multiplos = None
        num_multiplos = ''
        cantidad_num = 0
        total_num = 0
        promedio_todos_num = None

        print(opcion2)
        num1 = int(input('ingrese un numero: '))
        while num1 > 9 or num1 < 1:
            print('error de carga de numero, debe ingresar un numero entre 1 y 9.')
            num1 = int(input('ingrese un numero: '))

        secuencia = 1
        while secuencia != 0:
            secuencia = int(input('ingrese una secuencia de numeros, la carga finaliza con 0: '))
            cantidad_num += 1
            total_num += secuencia
            if (secuencia % num1) == 0:
                cantidad_num_multiplos += 1
                total_num_multiplos += secuencia
                num_multiplos += str(secuencia) + '-'
        promedio_multiplos = total_num_multiplos / cantidad_num_multiplos
        promedio_todos_num = total_num / cantidad_num
        print('los numeros multiplos del primero son:', num_multiplos)
        print('el promedio de los numeros ingresados que son multiplos del numero ingresado al principio:', promedio_multiplos.__round__())
        print('el promedio de todos  los numeros ingresados es de:', promedio_todos_num.__round__())
        if promedio_multiplos > promedio_todos_num:
            print('el promedio de los numeros multiplos es mayor al promedio de todos los numeros en general.')
        else:
            print('el promedio de los numeros multiplos no logro superar al promedio general de todos los numeros.')
    if opcion < 1 or opcion > 3:
        print('ERROR, POR FAVOR LEA BIEN Y VUELVA A INGRESAR UNA OPCION CORRECTA')
    print('-' * 75)
print('programa finalizado, muchas gracias por su visita.')
print('Autor:\n', _author_)
