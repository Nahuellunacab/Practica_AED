# MENU DE OPCIONES CON SECUENCIAS

menu = 'menu de opciones \n' \
       '1- ingresar una secuencia de numeros y se verifica cuantos son multiplos de 3 y 5 \n' \
       '2- ingresar un texto que finalize con un punto y se da cuantas palabras hay de mas de 4 letras en el texto \n' \
       '3- Ingresar el nombre y las notas finales de los alumnos y se indica el de peor calificacion \n' \
       '4- SALIR \n'
print(menu)
opcion = int(input('ingrese la opcion que desea elegir:'))


while opcion != 4:
    if opcion == 1:
        multiplos_3_5 = 0
        total_numeros = 0
        n = int(input('ingresar la secuencia de numeros(finaliza con 0):'))
        while n > 0:
            total_numeros += 1
            if n % 3 == 0 or n % 5:
                multiplos_3_5 += 1
            n = int(input('ingresar la secuencia de numeros:'))
        porcentaje = (multiplos_3_5 * 100) / total_numeros
        print('el porcentaje de los numeros multiplo de 3 y 5 es:', porcentaje, '%')
    if opcion == 2:
        bandera = False
        cantidad_letras = 0
        cantidad_palabras = 0
        texto = input('ingrese un texto que finaliza con un punto:')
        for i in texto:
            bandera = False
            if i != ' ' and i != '.':
                cantidad_letras += 1
            if i == ' ' or i == '.':
                if cantidad_letras >= 4:
                    cantidad_palabras += 1
                    bandera = True
                if cantidad_letras < 4:
                    bandera = False
            if bandera:
                cantidad_letras = 0
        print('cantidad de palabras con 4 o mas letras:', cantidad_palabras)
    if opcion == 3:
        peor_nota = 100
        alumno = None
        for i in range(3):
            nombre = input('ingrese el nombre del alumno:')
            nota = int(input('ingrese la nota final del alumno:'))
            if nota < peor_nota:
                peor_nota = nota
                alumno = nombre
        print('el alumno con peor nota es:', alumno, 'con una calificacion de:', peor_nota)
    print(menu)
    opcion = int(input('ingrese la opcion que desea elegir:'))
print('GRACIAS POR SU VISITA.')
