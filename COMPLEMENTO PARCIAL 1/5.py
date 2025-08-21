_author_ = 'Luna, Angel Nahuel. 89627'
menu = 'MENU DE OPCIONES:\n' \
       '----------------------------\n' \
       '1) TEMPERATURAS, MAYOR Y SEGUNDA MAYOR.\n' \
       '2) PROMEDIO DE VOCALES.\n' \
       '3) PORCENTAJE DE NUMEROS MULTIPLOS DE 3.\n' \
       '4) SALIR.'
opcion_1 = 'ingrese tres temperaturas en grados.\n' \
           ' Se le mostrara la temperatura mayor y la segunda mayor y luego la amplitud entre ambas.'
opcion_2 = 'ingrese un texto el cual sera evaluado y se le informara:\n' \
           '- Cantidad de vocales en el texto.\n' \
           '- Promedio de vocales.\n' \
           '- Porcentaje de vocales.\n'
opcion_3 = 'ingrese por teclado una serie de numeros y se le mostrara:\n' \
           '- Los numeros multiplos de 3.\n' \
           '- Porcentaje que respresentan con respecto al total de numeros cargados.\n'
opcion = 0
while opcion != 4:
    print(menu)
    opcion = int(input('ingrese la opcion que desea elegir: '))
    if opcion == 1:
        # opcion 1
        temp_mayor = None
        temp_segundo_mayor = None
        diferencia_de_temperaturas = None
        promedio_de_temperaturas = None

        print(opcion_1)
        temp1 = int(input('ingrese la temperatura 1:'))
        temp2 = int(input('ingrese la temperatura 2:'))
        temp3 = int(input('ingrese la temperatura 3:'))
        if temp1 > temp2 and temp1 > temp3:
            temp_mayor = temp1
            if temp2 > temp3:
                temp_segundo_mayor = temp2
            else:
                temp_segundo_mayor = temp3
        elif temp2 > temp3 and temp2 > temp1:
            temp_mayor = temp2
            if temp1 > temp3:
                temp_segundo_mayor = temp1
            else:
                temp_segundo_mayor = temp3
        elif temp3 > temp2 and temp3 > temp1:
            temp_mayor = temp3
            if temp1 > temp2:
                temp_segundo_mayor = temp1
            else:
                temp_segundo_mayor = temp2
        diferencia_de_temperaturas = temp_mayor - temp_segundo_mayor
        promedio_de_temperaturas = (temp_mayor + temp_segundo_mayor) / 2
        print('la temperatura mayor es:', temp_mayor, '°\n',
              'la temperatura segunda mayor es:', temp_segundo_mayor, '°')
        print('la diferencia entre las dos temperaturas mayores es:', diferencia_de_temperaturas, '°')
        print('el promedio entre las dos temperaturas mayores es:', promedio_de_temperaturas, '°')
    if opcion == 2:
        # variables auxiliares
        cantidad_letras = 0
        cantidad_vocales = 0
        vocales = 'aeiouáéíóú'
        porcentaje_vocales = None
        promedio_vocales = None

        print(opcion_2)
        texto = input('ingrese el texto a evaluar: ')
        texto.lower()
        for i in texto:
            if i != ' ' and i != '.':
                cantidad_letras += 1
                if i in vocales:
                    cantidad_vocales += 1
        porcentaje_vocales = (cantidad_vocales * 100) / cantidad_letras
        promedio_vocales = cantidad_letras / cantidad_vocales
        print('cantidad de vocales en el texto:', cantidad_vocales)
        print('porcentaje de vocales en el texto:', porcentaje_vocales)
        print('promedio de vocales en el texto', promedio_vocales)
    if opcion == 3:
        # variables auxiliares.
        total_n = 0
        multiplos_3 = 0
        n_multiplos_3 = ''
        porcentaje_multiplos_3 = None

        print(opcion_3)
        serie_n = int(input('ingrese una serie de numeros y finaliza con un numero negativo: '))
        while serie_n >= 0:
            total_n += 1
            if serie_n % 3 == 0:
                multiplos_3 += 1
                n_multiplos_3 += str(serie_n) + ' '
            serie_n = int(input('ingrese una serie de numeros y finaliza con un numero negativo: '))
        porcentaje_multiplos_3 = (multiplos_3 * 100) / total_n
        print('numeros multiplos de 3:', n_multiplos_3)
        print('porcentaje de numeros multiplos de 3:', porcentaje_multiplos_3.__round__(), '%')
    if opcion > 4 or opcion < 0:
        print('OPCION INCORRECTA POR FAVOR LEA BIEN LA CONSIGNA E INGRESE UNA OPCION CORRECTA.')

    print('-' * 75)
print('fin del programa muchas gracias por su visita.')
print('Autor:', _author_)
