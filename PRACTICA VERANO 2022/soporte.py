def menu_opciones():
    print('MENU DE OPCIONES:\n'
          '----------------------------\n'
          '1 - Cargar datos.\n'
          '2 - .\n'
          '3 - .\n'
          '4 - .\n'
          '5 - .\n'
          '6 - .\n'
          '7 - .\n'
          '8 - .\n'
          '9 - SALIR.\n')


def validacion_eleccion():
    print('~' * 140)
    menu_opciones()
    eleccion = int(input('Ingrese la opcion que desee elegir: '))
    print('~' * 140)
    while eleccion <= 0 or eleccion > 9:
        print('Error la opcion ingresada no es correcta, por favor ingrese nuevamente.')
        print('~' * 140)
        menu_opciones()
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
    return eleccion
