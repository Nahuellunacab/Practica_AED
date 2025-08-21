# SILABA "MO"


def test():
    # variables auxiliares:
    letras_palabras = palabras4 = palabrasx_y = cantidad_palabras = cantidad_letras = palabrasMo = 0
    letrasx_y = expresionMo = False
    letrasAnt = ''
    texto = input('ingrese un texto que finalize con un punto:')
    while texto[-1] != '.':
        print('el texto debe finalizar con un punto para poder analizarlo:\n')
        texto = input('ingrese un texto que finalize con un punto:')
    for i in texto:
        # si i es una letra
        if i != ' ' and i != '.':
            cantidad_letras += 1
            letras_palabras += 1
            if i == 'x' or i == 'y':
                letrasx_y = True
            if letrasAnt == 'm' and i == 'o':
                expresionMo = True

        elif i == ' ' or i == '.':
            cantidad_palabras += 1
            if letras_palabras > 4:
                palabras4 += 1
            letras_palabras = 0
            if letrasx_y:
                palabrasx_y += 1
            letrasx_y = False
            if expresionMo:
                palabrasMo += 1
            expresionMo = False
        letrasAnt = i
    promletras = cantidad_letras / cantidad_palabras
    print('--->RESULTADOS:')
    print('------cantidad de palabras con mas de 4 letras:', palabras4)
    print('------Cantidad de palabras con al menos una x o una y:', palabrasx_y)
    print('------Promedio de letras por palabras:', promletras.__round__())
    print('------Cantidad de palabras con la expresion "mo":', palabrasMo)


test()
