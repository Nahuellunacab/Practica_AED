def validar_positivo(mensaje='Ingrese un valor positivo: '):
    """
    Permite cargar un valor entero controlando que el mismo sea positivo
    :param mensaje: Mensaje a mostrar al usuario
    :return: Un valor entero positivo
    """
    n = int(input(mensaje))
    while n <= 0:
        print('Valor incorrecto!')
        n = int(input(mensaje))

    return n


def validar_rango(desde, hasta, mensaje='Ingrese un valor: '):
    """
    Permite cargar un valor entero controlando que el mismo se encuentre
    comprendido en el intervalo [desde; hasta]
    :param desde: El límite inferior del intervalo
    :param hasta: El límite superior del intervalo
    :param mensaje: El mensaje a mostrar al usuario
    :return: Un valor entero comprendido en [desde; hasta]
    """
    n = int(input(mensaje))
    while n < desde or n > hasta:
        print('Valor incorrecto!')
        n = int(input(mensaje))

    return n
