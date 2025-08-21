_author_ = 'Luna, Angel Nahuel\n Legajo: 89627\n Comision: 1k10'
"""" 1) Ingresar una secuencia de números, la carga termina cuando el usuario ingrese el numero 0,\n
        determinar el acumulado total de todos los números que estén entre los valores 15 y 25,\n
        ademas determine cual es la cantidad de números pares que se ingresaron.\n
        Por ultimo muestre y determine el promedio que se obtiene entre los valores acumulados entre 15 y 25\n
        y la cantidad total de números procesados para ese rango.
     2) Ingrese  cantidad de toneladas de granos que tres provincias produjeron, calcule el promedio de granos producidos.\n
      Luego determine cuantos de esas cantidades superan al promedio.
     3) Terminar el Programa """
menu = 'MENU DE OPCIONES:\n' \
       '----------------------------------\n' \
       '1) ANALISIS DE UNA SECUENCIA DE NUMEROS.\n' \
       '2) PRODUCCION DE GRANOS EN TRES PROVINCIAS.\n' \
       '3) SALIR.\n'
OPCION1 = 'ingresar una secuencia de numeros, la carga finaliza con 0,\n' \
          'se le determinara el acumulado total de los numeros que esten entre 15 y 25,\n' \
          'ademas se le determinara la cantidad de numeros pares que fueron ingresados\n' \
          'luego se le muestra el promedio de los numeros acumulados que estan entre 15 y 25 sobre el\n' \
          'total de los numeros en ese rango. '
OPCION2 = 'ingrese la cantidad de granos que tres provincias produjeron y se le determinara\n' \
          'el promedio de granos de las tres provincias y si alguna provincia supera el promedio.'
opcion = 1
while opcion != 3:
    print(menu)
    opcion = int(input('ingrese la opcion que desee ejecutar: '))
    print('-' * 100)
    if opcion == 1:
        # variables auxiliares:
        secuencia = 1
        acumulado_15_25 = 0
        total_15_25 = 0
        num_par = 0
        promedio_num_15_25 = None

        print(OPCION1)
        while secuencia != 0:
            secuencia = int(input('ingrese una secuencia de numeros la carga finaliza con 0: '))
            if secuencia >= 15 and secuencia <= 25:
                acumulado_15_25 += secuencia
                total_15_25 += 1
            if (secuencia % 2) == 0 and secuencia != 0:
                num_par += 1
        promedio_num_15_25 = acumulado_15_25 // total_15_25
        print('el total acumulado de los numeros comprendidos entre 15 y 25 es:', acumulado_15_25)
        print('cantidad de numero pares ingresados:', num_par)
        print('el promedio de los numeros que se acumularon entre 15 y 25\n'
              ' y el total de los mismos es:', promedio_num_15_25)
    elif opcion == 2:
        # variables auxiliares:

        print(OPCION2)
        provincia1 = int(input('ingrese la cantidad de granos producidos: '))
        provincia2 = int(input('ingrese la cantidad de granos producidos: '))
        provincia3 = int(input('ingrese la cantidad de granos producidos: '))

        promedio_produccion = (provincia1 + provincia2 + provincia3) / 3
        print('el promedio de produccion de las tres provincias es:', promedio_produccion)
        if provincia1 > promedio_produccion:
            print('la provincia 1 supera al promedio de produccion:', provincia1)
        elif provincia2 > promedio_produccion:
            print('la provincia 2 supera el promedio de produccion:', provincia2)
        elif provincia3 > promedio_produccion:
            print('la provincia 3 supera el promedio de produccion:', provincia3)
    elif opcion < 1 or opcion > 3:
        print('ERROR, POR FAVOR LEA BIEN Y VUELVA A INGRESAR UNA OPCION CORRECTA')
    print('-' * 100)
print('programa finalizado, muchas gracias por su visita.')
print('Autor:\n', _author_)
