"""" 1- Desarrollar un programa controlado por un menú de opciones que:
 1.) Ingrese los nombres y precios de tres productos. Determine y muestre el
    nombre del producto de menor precio. Calcule y muestre el porcentaje del
    menor precio respecto del total de precios.
 2.) Cargue por teclado un texto y muestre cuantas veces aparece la letra x en
    el mismo.
 3.) Ingrese por teclado una secuencia de n números enteros, a razón de uno
    por vuelta de ciclo. Determine el promedio de todos los números cargados
    que hayan sido mayores que un valor x
    recibido inicialmente.
 4.) Ingrese por teclado números enteros y determine el porcentaje de los
    números positivos respecto del total, la carga finaliza con un número igual a
    0."""

_author_ = 'Luna, Angel Nahuel. 89627'

menu = 'MENU DE OPCIONES:\n' \
       '----------------------------\n' \
       '1) PRODUCTOS DE SUPER.\n' \
       '2) APARICCIONES DE LA LETRA "X" EN UN TEXTO.\n' \
       '3) MAYOR DE UNA SECUENCIA DE NUMEROS.\n' \
       '4) PORCENTAJE DE NUMERO POSITIVOS EN N NUMEROS.\n' \
       '5) SALIR.\n'
'variables declaradas'
# opcion 2
menor = None
nombre_menor = None
total_de_precios = None
porcentaje_de_menor = None
# opcion 3
n = 1
total_x = 0
numeros_mayores_condicional = 0
# opcion 4
total_numeros = 0
total_positivos = 0
porcentaje_numeros_positivos = 0

# se crea la variable para que ingrese automaticamente al ciclo
opcion = 1

while opcion != 5:
    print(menu)
    opcion = int(input('ingrese la opcion que desee ejecutar: '))
    if opcion == 1:
        nombre1 = input('ingrese el nombre del producto 1: ')
        precio1 = int(input('ingrese el precio del producto 1: '))
        nombre2 = input('ingrese el nombre del producto 2: ')
        precio2 = int(input('ingrese el precio del producto 2: '))
        nombre3 = input('ingrese el nombre del producto 3: ')
        precio3 = int(input('ingrese el precio del producto 3: '))
        if precio1 < precio2 and precio1 < precio3:
            menor = precio1
            nombre_menor = nombre1
        elif precio2 < precio1 and precio2 < precio3:
            menor = precio2
            nombre_menor = nombre2
        else:
            menor = precio3
            nombre_menor = nombre3

        total_de_precios = precio1 + precio2 + precio3
        porcentaje_de_menor = (menor * 100) / total_de_precios
        print('el producto de menor precio es:', nombre_menor, 'con un precio de:', menor, '$')
        print('el porcentaje del precio del menor con respecto a los demas productos es:',
              porcentaje_de_menor.__round__(), '%')
    elif opcion == 2:
        texto = input('ingrese el texto que desee analizar: ')
        texto.lower()
        for i in texto:
            if i == 'x':
                total_x += 1
        print('total de letras "x" en el texto ingresado: ', total_x)
    elif opcion == 3:
        condicional = int(input('ingrese el numero condicional: '))
        while n != 0:
            n = int(input('ingrese un numero(finaliza con 0): '))
            if n > condicional:
                numeros_mayores_condicional += 1
        print('cantidad de numeros mayores a', condicional, 'son:', numeros_mayores_condicional)
    elif opcion == 4:
        num = int(input('ingrese numeros a evaluar, la carga finaliza con 0: '))
        while num != 0:
            total_numeros += 1
            if num > 0:
                total_positivos += 1
            num = int(input('ingrese numeros a evaluar, la carga finaliza con 0: '))
        porcentaje_numeros_positivos = (total_positivos * 100) / total_numeros
        print('cantidad de numeros positivos ingresados:', total_positivos)
        print('porcentaje de numeros positivos: ', porcentaje_numeros_positivos.__round__(), '%')
    elif opcion > 5 or opcion <= 0:
        print('opcion incorrecta, porfavor lea bien e ingrese una opcion valida.')
print('programa finalizado muchas gracias por su visita.')
print('autor:', _author_)
