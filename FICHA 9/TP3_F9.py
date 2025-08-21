def test():
    # auxiliares
    entren1n2 = 0
    totalNumeros = 0
    resultado = None
    numImpar = False
    NumParImpar = False
    numanterior = 0

    n1 = int(input('ingrese el valor de n1: '))
    n2 = int(input('ingrese el valor de n2: '))

    numero = 1
    while numero != 0:
        numero = int(input('ingrese un numero las carga finaliza con 0: '))
        totalNumeros += 1
        if n1 < numero < n2:
            entren1n2 += 1
        if numanterior % 2 != 0:
            numImpar = True
        if numero % 2 == 0 and numImpar:
            NumParImpar = True
            numImpar = False
        if NumParImpar:
            resultado = 'Si, algun momento sucedio que se ingreso un numero impar seguido de un par.'
        else:
            resultado = 'No, no sucedio que se ingreso un numero impar seguido de un par.'

        numanterior = numero

    porcentajen1n2 = (entren1n2 * 100) / totalNumeros

    print('-->RESULTADOS:')
    print('------Cantidad de numeros entre n1 y n2:', entren1n2)
    print('------Porcentaje de numeros entre n1 y n2 con respecto al total de numeros:', porcentajen1n2)
    print('------', resultado)


test()
