_author_ = 'Luna, Angel Nahuel\n Legajo: 89627\n Comision: 1k10'
"""" 1.) Ingrese los montos totales de las ventas de cuatro artículos.
         Determine y muestre el monto promedio de ventas e indique además cuántos de los totales
         de ventas ingresados superan dicho promedio.

     2.) Ingrese una secuencia de números enteros. 
         La carga finaliza cuando el usuario ingresa un valor negativo. 
         Determinar cuántos de esos números son múltiplos de un número n
         (que se carga por teclado al comenzar el programa).
         Determine además el porcentaje que representa esa cantidad sobre el total de números leídos.

     3.) Terminar el programa. """
#OK
menu = 'MENU DE OPCIONES:\n' \
       '----------------------------------\n' \
       '1) ANALISIS DE VENTAS DE ARTICULOS.\n' \
       '2) ANALISIS DE SECUENCIA DE NUMEROS ENTEROS.\n' \
       '3) SALIR.\n'
#OK
OPCION1 = 'ingrese el monto total de las ventas de cuatro articulos y se le mostrara\n' \
          'el promedio de ventas y se le mostrara cual o cuales ventas superan el promedio.'
#OK
OPCION2 = 'ingrese una secuencia de numeros enteros ' \
          'la carga finaliza con un numero negativo\n' \
          'antes de eso usted debera ingresar un numero "n" y se ' \
          'determinara cuantos numeros de la secuencia\n' \
          'son multiplos del numero "n" ' \
          'ademas se le mostrara el porcentaje\nque representan esos numeros' \
          ' con respecto al total de los numeros de la secuencia.'
#OK
opcion = 1
#OK
while opcion != 3:
#OK
    print(menu)
#OK
    opcion = int(input('ingrese la opcion que desee ejecutar: '))
    print('-' * 100)
#OK
    if opcion == 1:
        # variables auxiliares:
#OK
        cantidad_superior_promedio = 0

#OK
        print(OPCION1)
#OK
#LOS MONTOS DEBERIAN SER FLOAT
        venta1 = int(input('--->ingrese el monto total de ventas del articulo 1: '))
        venta2 = int(input('--->ingrese el monto total de ventas del articulo 2: '))
        venta3 = int(input('--->ingrese el monto total de ventas del articulo 3: '))
        venta4 = int(input('--->ingrese el monto total de ventas del articulo 4: '))
        print('RESULTADOS:')
#OK
        promedio_de_ventas = (venta1 + venta2 + venta3 + venta4) / 4
#OK
        print('el monto promedio de ventas es:', promedio_de_ventas)
#OK
        if venta1 > promedio_de_ventas:
#OK
            cantidad_superior_promedio += 1
#OK
        if venta2 > promedio_de_ventas:
            cantidad_superior_promedio += 1
#OK
        if venta3 > promedio_de_ventas:
            cantidad_superior_promedio += 1
#OK
        if venta4 > promedio_de_ventas:
            cantidad_superior_promedio += 1
#OK
        print('la cantidad de montos que superan al promedio es: ', cantidad_superior_promedio)

#OK
    elif opcion == 2:
        print(OPCION2)
        # variables auxiliares:
#OK
        secuencia = 0
        total_num = 0
        num_multiplos_de_n = 0
        acumulacion_num_multiplos = 0
        porcentaje = None

#OK
        n = int(input('ingrese el numero "n": '))
        print('COMIENZA LA CARGA DE NUMEROS DE LA SECUENCIA:')
#OK
        while secuencia >= 0:
#OK
            secuencia = int(input('--->ingrese un numero, la carga finaliza con un numero negativo: '))
#DEBERIA INCREMENTAR EL TOTAL ANTES DE LA ENTRADA, SINO CUENTA TAMBIEN EL VALOR NEGATIVO
            total_num += 1
#OK
            if (secuencia % n) == 0:
#OK
                num_multiplos_de_n += 1
#OK
                acumulacion_num_multiplos += secuencia

#DEBE VERIFICAR QUE EL DENOMINADOR SEA DIFERENTE DE 0
#OK, DEBERIA RESTAR 1 A TOTAL_NUM PARA DESCARTAR EL NEGATIVO
        porcentaje = (num_multiplos_de_n * 100) / total_num
#OK
        print('cantidad de numeros que son multiplos de "n":', num_multiplos_de_n)
#OK
        print('el porcentaje de numeros multiplos con respecto al total es de: ', porcentaje, '%')

    elif opcion < 1 or opcion > 3:
        print('ERROR, POR FAVOR LEA BIEN Y VUELVA A INGRESAR UNA OPCION CORRECTA')
    print('-' * 100)
print('programa finalizado, muchas gracias por su visita.')
print('Autor:\n', _author_)
