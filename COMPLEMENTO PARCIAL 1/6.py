_author_ = 'Luna, Angel Nahuel\n Legajo: 89627\n Comision: 1k10'
"""" consigna """
menu = 'MENU DE OPCIONES:\n' \
       '----------------------------------\n' \
       '1) jugadores de golf.\n' \
       '2) analisis de texto con vocal.\n' \
       '3) SALIR.\n'
opcion1 = 'ingrese el handicap de tres jugadores y sus golpes reales\n' \
          'y se le mostrara el ganador y sus respectivas diferencias.'
opcion2 = 'ingrese un texto y se le mostrara si aparecio al menos\n' \
          ' una vocal despues de la mitad del texto ingresado'
opcion = 1
while opcion != 0:
    print(menu)
    opcion = int(input('ingrese la opcion que desee ejecutar: '))
    if opcion == 1:
        # variables auxiliares:
        diferencia1 = None
        diferencia12 = None
        diferencia2 = None
        diferencia21 = None
        diferencia3 = None
        diferencia31 = None

        print(opcion1)
        handicap1 = int(input('ingrese el handicap del jugador 1:'))
        golpes1 = int(input('ingrese los golpes del jugador 1:'))
        handicap2 = int(input('ingrese el handicap del jugador 2:'))
        golpes2 = int(input('ingrese los golpes del jugador 2:'))
        handicap3 = int(input('ingrese el handicap del jugador 3:'))
        golpes3 = int(input('ingrese los golpes del jugador 1:'))

        golpe_final1 = golpes1 - handicap1
        golpe_final2 = golpes2 - handicap2
        golpe_final3 = golpes3 - handicap3

        if golpe_final1 < golpe_final2 and golpe_final1 < golpe_final3:
            print('el ganador fue el jugador numero 1:', golpe_final1, 'golpes')
            diferencia1 = golpe_final2 - golpe_final1
            diferencia12 = golpe_final3 - golpe_final1
            print('la diferencia de golpes con el jugador 2 fue de :', diferencia1, 'golpes')
            print('la diferencia de golpes con el jugador 3 fue de :', diferencia12, 'golpes')
        elif golpe_final2 < golpe_final1 and golpe_final2 < golpe_final3:
            print('el ganador fue el jugador numero 2:', golpe_final2, 'golpes')
            diferencia2 = golpe_final1 - golpe_final2
            diferencia21 = golpe_final3 - golpe_final2
            print('la diferencia de golpes con el jugador 1 fue de:', diferencia2, 'golpes')
            print('la diferencia de golpes con el jugador 3 fue de:', diferencia21, 'golpes')
        else:
            print('el ganador fue el jugador numero 3:', golpe_final3, 'golpes')
            diferencia3 = golpe_final1 - golpe_final3
            diferencia31 = golpe_final2 - golpe_final3
            print('la diferencia de golpes con el jugador 1 fue de:', diferencia3, 'golpes')
            print('la diferencia de golpes con el jugador 2 fue de:', diferencia31, 'golpes')
    if opcion == 2:
        # variables auxiliares:
        cantidad_de_caracteres = 0
        vocales = 'aeiouáéíóú'
        bandera = False

        print(opcion2)
        texto = input('ingrese un texto a analizar: ')
        mitad_de_texto = len(texto) // 2
        texto.lower()
        for i in texto:
            cantidad_de_caracteres += 1
            if cantidad_de_caracteres >= mitad_de_texto:
                if i in vocales:
                    bandera = True
        if bandera:
            print('si hay una vocal despues de la mitad del texto.')
        else:
            print('no hay vocales despues de la mitad del texto ingresado.')
    print('-' * 75)
print('programa finalizado, muchas gracias por su visita.')
print('Autor:\n', _author_)
