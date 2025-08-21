#  EJERCICIO TIPO PARCIAL
_author_ = 'Luna, Angel Nahuel. 89627'
menu = '1- ingrese el nombre de los atletas y el tiempo en segundos y se le dice quien gano y si rompio el record.\n' \
       '2- ingresar un texto para determinar cuantas p tiene y cuantas letras j tiene.\n' \
       '3- Salir\n'
print(menu)
opcion = int(input('ingrese la opcion que desee:'))

while opcion != 3:
    if opcion == 1:
        tiempo_ganador = 9999999999999999999999
        atleta_ganador = None
        for i in range(3):
            nombre = input('ingrese el nombre del atleta:')
            tiempo = int(input('ingrese el tiempo expresado en segundos:'))
            if tiempo < tiempo_ganador:
                tiempo_ganador = tiempo
                atleta_ganador = nombre
        print('el atleta ganador fue:', atleta_ganador, 'con un tiempo de:', tiempo_ganador, 'segundos')
        if tiempo_ganador < 850:
            print('el atleta ganador rompio el record de 850 segundos, felicidades !!')
        else:
            print('el atleta ganador no rompio el record de 850 segundos.')
    if opcion == 2:
        letras_P = 0
        letras_J = 0
        total_de_letras = 0
        texto = input('ingrese un texto que finalize con un punto:')
        texto.lower()
        for i in texto:
            if i != ' ' and i != '.':
                total_de_letras += 1
            if i == 'p':
                letras_P += 1
            if i == 'j':
                letras_J += 1
            if i == '.':
                break
        porcentaje_J = (letras_J * 100) / total_de_letras
        porcentaje_P = (letras_P * 100) / total_de_letras
        print('total de letras "p":', letras_P, '\ncantidad letras "j":', letras_J)
        print('porcentaje de letras J:', porcentaje_J.__round__(), '%')
        print('porcentaje de letras p:', porcentaje_P.__round__(), '%')
        print('total de letras:', total_de_letras)
    print('-' * 1000)
    print(menu)
    opcion = int(input('ingrese la opcion que desee:'))

print('AUTOR:', _author_)
