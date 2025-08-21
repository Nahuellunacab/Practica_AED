def test():
    # auxiliares:
    divisibles4 = 0
    contador_numeros = 0
    primer_numero = None
    veces_primer_numero = 0
    numAnt2 = None
    numAnt1 = None
    secuencia123 = False
    veces_secuencia123 = 0

    numero = int(input('ingrese una secuencia de numeros que finaliza con un 0: '))
    mayorImpar = numero
    while numero != 0:
        contador_numeros += 1
        if numero % 4 == 0:
            divisibles4 += 1
        if numero % 2 != 0:
            if numero > mayorImpar:
                mayorImpar = numero
        if contador_numeros == 1:
            primer_numero = numero
        if numero == primer_numero:
            veces_primer_numero += 1
        if numAnt2 == 1 and numAnt1 == 2 and numero == 3:
            secuencia123 = True
        if secuencia123:
            veces_secuencia123 += 1
            secuencia123 = False

        numAnt2 = numAnt1
        numAnt1 = numero
        numero = int(input('ingrese una secuencia de numeros que finaliza con un 0: '))

    print('-->RESULTADOS: ')
    print('------Cantidad de numeros divisibles por 4:', divisibles4)
    print('------Mayor de los numeros impares ingresados:', mayorImpar)
    print('------Cantidad de veces que se ingreso el primer numero:', veces_primer_numero)
    print('------Cantidad de veces que ingreso la secuencia 1-2-3:', veces_secuencia123)


test()
