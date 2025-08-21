_author_ = 'Luna, Angel Nahuel\n Legajo: 89627\n Comision: 1k10'
"""" consigna """
menu = 'MENU DE OPCIONES:\n' \
       '----------------------------------\n' \
       '1) .\n' \
       '2) analisis de cadena de caracteres.\n' \
       '3) SALIR.\n'
opcion2a = 'ingrese el numero de corredores,\n' \
           'ingrese el tiempo en el que recorrieron una carrera de aventura,\n' \
           'luego se le informara el ganador, el tiempo del ultimo en llegar,\n' \
           'el promedio de tiempo de todos los competidores,\n' \
           'y si el ganador tuvo una diferencia "d" (usted debe ingresar d)'
opcion2b = 'ingrese una cadena de caracteres y se le informara la suma de los digitos pares\n' \
           'que hay en la secuencia ingresada.'
opcion = 1
while opcion != 3:
    print(menu)
    opcion = int(input('ingrese la opcion que desee ejecutar: '))
    if opcion == 1:
        # variables auxiliares:

        pass
    if opcion == 2:
        # variables auxiliares:
        digitos = '0123456789'
        suma = 0

        op = input('ingrese que opcion deseea elegir(a o b):')
        op.lower()
        if op == 'a':

            pass
        elif op == 'b':
            print(opcion2b)
            caracteres = input('ingrese una cadena de caracteres:')
            for i in caracteres:
                if i in digitos:
                    transfor = int(i)
                    if transfor % 2 == 0:
                        suma += transfor
            print('la suma de los caracteres pares es:', suma)
    if opcion < 1 or opcion > 3:
        print('ERROR, POR FAVOR LEA BIEN Y VUELVA A INGRESAR UNA OPCION CORRECTA')
    print('-' * 75)
print('programa finalizado, muchas gracias por su visita.')
print('Autor:\n', _author_)
