""""""


# Se construye el arreglo.
class Arreglo:
    def __init__(self):
        pass

    # Se imprime el arreglo.
    """ def __str__(self):
        res = ''
        res += ''
        res += ''
        res += ''
        res += ''
        res += ''
        return res"""


def to_string(venta):
    res = ""
    res += "\n numero de factura :" + str(venta.numero)
    res += "  -importe:" + str(venta.importe)
    res += "  -tipo de factura:" + str(venta.tipo_fac)
    res += "  -apellido:" + str(venta.apellido)
    res += "  -tipo de perfume:" + str(venta.tipo_perf)
    return res


# PUNTO 1
def carga_De_Datos(vec):
    pass


# PUNTO 2
def mostrar_datos(vec):
    for i in range(len(vec)):
        print(vec[i])


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tPARCIAL 4')
    eleccion = 0
    vec = []
    while eleccion != 7:
        print('~' * 140)
        print('MENU DE OPCIONES:\n'
              '----------------------------\n'
              '1 - \n'
              '2 - \n'
              '3 - \n'
              '4 - \n'
              '5 - \n'
              '6 - \n'
              '7 - SALIR\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
        if eleccion == 7:
            print('FIN DEL PROGRAMA')
            break

        elif eleccion == 1:
            pass
        elif eleccion == 2:
            pass
        elif eleccion == 3:
            pass
        elif eleccion == 4:
            pass
        elif eleccion == 5:
            pass
        elif eleccion == 6:
            pass
        else:
            print('La opcion que eligio no es correcta, por favor ingrese nuevamente su eleccion.')


if __name__ == '__main__':
    principal()
