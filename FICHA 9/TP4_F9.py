# INICIO CON LA SILABA "PA"

def test():
    # VARIABLES AUXILIARES:
    contador_letras_palabras = 0
    letra_anterior = None
    palabrasPA_n = palabras_letras_vocales = vocalescont = 0
    bandera = bandera2 = False
    vocales = 'aeiouáéíóúAEIOUÁÉÍÓÚ'

    # INICIO DEL PROGRAMA.
    texto = input('ingrese un texto a analizar: ')
    for i in texto:
        if i != ' ' and i != '.':
            contador_letras_palabras += 1
        if contador_letras_palabras > 3:
            if i in vocales:
                vocalescont += 1
        if contador_letras_palabras == 2 and i.lower() == 'a' and letra_anterior.lower() == 'p':
            bandera = True
        if i == ' ' or i == '.':
            contador_letras_palabras = 0
            if letra_anterior.lower() == 'n':
                bandera2 = True
            if bandera and bandera2:
                palabrasPA_n += 1
            bandera = bandera2 = False
            if vocalescont >= 2:
                palabras_letras_vocales += 1
            vocalescont = 0

        letra_anterior = i
    print('RESULTADOS:')
    print('--->Cantidad de palabras que empiezan con pa y terminan con n:', palabrasPA_n)
    print('--->Cantidad de palabras con mas de dos vocales despues de la tercera letra:', palabras_letras_vocales)


test()
