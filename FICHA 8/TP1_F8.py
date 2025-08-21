"""1. Menu de Opciones con secuencias
Escribir un programa que le permita al usuario, a través de un menú de opciones, las siguientes operaciones:

a) Generar una serie n de números (n ingresado por teclado y validando que sea mayor a cero) y mostrar la suma de los cuadrados

b) Ingresar un texto finalizado por un punto y determinar la cantidad de palabras que finalizan con vocales

c) Ingresar una serie de números (la carga finaliza con cero) y determinar si hay mayor cantidad de valores pares o de impares

d) Salir
"""

menu = 'Menu de opciones\n'\
    '*************************************\n'\
    '1- Suma de cuadrados\n'\
    '2- Cantidad de palabras que terminan en vocales\n'\
    '3- Determinar la cantidad de pares e impares\n'\
    '4- Salir\n'
opcion = 0
vocales = 'aeiouAEIOU'

while opcion != 4:
    print(menu)
    opcion = int(input("Ingrese la opción:"))

    if opcion == 1:
        n = 0
        suma = 0
        while n <= 0:
            n = int(input("Ingrese un numero:"))
            if n <= 0:
                print("Error! El numero ingresado debe ser mayor a cero!")
        for valor in range(1, n+1):
            suma += valor**2
        print("La suma de los cuadrados del 1 al", n, "es", suma)

    elif opcion == 2:
        texto = input("Ingrese el texto a analizar, finaliza con un punto:")
        caranterior = ' '
        cpalabras = 0
        for caracter in texto:
            if caracter == ' ' or caracter == '.':
                if caranterior in vocales:  # la palabra termina en vocal
                    cpalabras += 1

            caranterior = caracter
        print("La cantidad de palabras que terminan con vocales son:", cpalabras, "palabras")

    elif opcion == 3:
        cpares = cimpares = 0
        n = int(input("Ingrese un número (la carga finaliza con cero):"))
        while n != 0:
            if n % 2 == 0:
                cpares += 1
            else:
                cimpares += 1
            n = int(input("Ingrese otro numero:"))

        if cpares > cimpares:
            print("Hay una mayor cantidad de numeros pares que impares")
        else:
            print("Hay una mayor cantidad de numeros impares que pares")
