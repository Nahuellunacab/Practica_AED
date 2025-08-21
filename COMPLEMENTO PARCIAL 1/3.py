# ejercicio de preparacion
_author_ = 'Luna, Angel Nahuel. 89627'

menu = '|---MENU DE OPCIONES---|\n' \
       '----------------------------------------\n' \
       '1- Se ingresan tres temperaturas y se informan datos.\n' \
       '2- procesar cantidad de vocales en texto y promedio.\n' \
       '3- SALIR DEL PROGRAMA.\n\n' \
       'Ingrese su opcion: '
punto1 = 'ingresar tres temperaturas y se le va a informar:\n' \
         '- La mayor temperatura.\n' \
         '- La menor temperatura.\n' \
         '- La diferencia entre la mayor y la menor.\n' \
         '- El promedio de las temperaturas ingresadas.\n'
punto2 = 'ingresar una cadena de caracteres y se informa la cantidad de vocales que hay en el texto,\n' \
         'y el porcentaje de las vocales con respecto al total de letras.'
opcion = 0

while opcion != 3:
    opcion = int(input(menu))
    if opcion == 1:
        mayor = 0
        menor = 0
        diferencia = 0
        promedio_temperaturas = 0
        print(punto1)
        temperatura1 = float(input('ingrese la temperatura 1:'))
        temperatura2 = float(input('ingrese la temperatura 2:'))
        temperatura3 = float(input('ingrese la temperatura 3:'))
        if temperatura1 != temperatura2 and temperatura1 != temperatura3 and temperatura2 != temperatura3:
            if temperatura1 > temperatura2 and temperatura1 > temperatura2:
                mayor = temperatura1
                print('la temperatura 1 es la mayor ingresada:', mayor, '°')
            elif temperatura2 > temperatura1 and temperatura2 > temperatura3:
                mayor = temperatura2
                print('la temperatura 2 es la mayor ingresada:', mayor, '°')
            elif temperatura3 > temperatura1 and temperatura3 > temperatura2:
                mayor = temperatura3
                print('la temperatura 3 es la mayor ingresada:', mayor, '°')
            if temperatura1 < temperatura2 and temperatura1 < temperatura3:
                menor = temperatura1
                print('la temperatura 1 es la menor ingresada:', menor, '°')
            elif temperatura2 < temperatura1 and temperatura2 < temperatura3:
                menor = temperatura2
                print('la temperatura 2 es la menor ingresada:', menor, '°')
            elif temperatura3 < temperatura2 and temperatura3 < temperatura1:
                menor = temperatura3
                print('la temperatura 3 es la menor ingresada:', menor, '°')
        if temperatura1 == temperatura2 and temperatura1 != temperatura3:
            if temperatura1 > temperatura3:
                mayor = temperatura1
                menor = temperatura3
                print('la temperatura 1 y 2 son las mayores ingresadas:', temperatura1, '°')
                print('la temperatura 3 es la menor:', menor, '°')
            if temperatura1 < temperatura3:
                menor = temperatura1
                mayor = temperatura3
                print('la temperatura 3 es la mayor:', mayor, '°')
                print('la temperatura 1 y 2 son las menores ingresadas:', menor, '°')
        if temperatura1 == temperatura3 and temperatura1 != temperatura2:
            if temperatura1 > temperatura2:
                mayor = temperatura1
                menor = temperatura2
                print('la temperatura 2 es la menor:', menor, '°')
                print('las temperaturas 1 y 3 son las mayores:', mayor, '°')
            if temperatura1 < temperatura2:
                menor = temperatura1
                mayor = temperatura2
                print('la temperatura 2 es la mayor:', mayor, '°')
                print('las temperaturas 1 y 3 son las menores:', menor, '°')
        if temperatura2 == temperatura3 and temperatura2 != temperatura1:
            if temperatura2 > temperatura1:
                mayor = temperatura2
                menor = temperatura1
                print('la temperatura 1 es la menor:', menor, '°')
                print('las temperaturas 2 y 3 son las mayores:', mayor, '°')
            if temperatura2 < temperatura1:
                menor = temperatura2
                mayor = temperatura1
                print('la temperatura 1 es la mayor:', mayor, '°')
                print('las temperaturas 2 y 3 son las menores:', menor, '°')
        if temperatura1 == temperatura2 and temperatura1 == temperatura3:
            print('todas las temperaturas son iguales')
        diferencia = mayor - menor
        promedio_temperaturas = (temperatura1 + temperatura2 + temperatura3) / 3
        print('la diferencia entre la mayor y la menor es:', diferencia, '°')
        print('el promedio de las tres temperaturas es:', promedio_temperaturas.__round__(), '°')
    if opcion == 2:
        vocales = 'aeiou'
        total_vocales = 0
        total_letras = 0
        porcentaje_vocales = 0
        print(punto2)
        texto = input('ingrese el texto: ')
        texto.lower()
        for i in texto:
            if i != ' ' and i != '.':
                total_letras += 1
            if i in vocales:
                total_vocales += 1
        porcentaje_vocales = (total_vocales * 100) / total_letras
        print('el total de vocales que hay en el texto es:', total_vocales)
        print('el promedio de las vocales con respecto al texto es:', porcentaje_vocales.__round__(), '%')
    print('-' * 1000)
print('MUCHAS GRACIAS POR HABER VISITADO NUESTRO PROGRAMA')
print('AUTOR:', _author_)
