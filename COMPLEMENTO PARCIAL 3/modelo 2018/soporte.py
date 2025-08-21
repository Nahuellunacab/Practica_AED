# Se construye el arreglo.
import random


class Servicios:
    def __init__(self, ID, nombre, tipo, importe, personal):
        self.numero = ID
        self.nombre = nombre
        self.servicio = tipo
        self.importe = importe
        self.cantidad = personal


def to_string(arreglo):
    res = ''
    res += '\n Numero: ' + str(arreglo.numero)
    res += ' - Nombre: ' + str(arreglo.nombre)
    res += ' - Tipo: ' + str(arreglo.servicio)
    res += ' - Importe: ' + str(round(arreglo.importe, 2))
    res += ' - Cantidad: ' + str(arreglo.cantidad)
    return res


# menu de opciones.
def menuOpciones():
    print('1- Carga de datos.\n'
          '2- Muestra de datos cargados ordenados de mayor a menor segun el tipo de servicio.\n'
          '3- Cantidad de servicios por tipo.\n'
          '4- Busqueda de servicio especifico.\n'
          '5- Salir.\n')


# Se valida que el usuario ingrese un numero mayor a 0.
def validacionNumero():
    n = int(input('Ingrese la cantidad de servicios que desee que se carguen: '))
    while n <= 0:
        print('ERROR, el numero debe ser mayor a 0.')
        n = int(input('Ingrese la cantidad de servicios que desee que se carguen: '))
    return n


def cargaAutomatica(vec, n):
    nombres = ('ganaderia', 'pescaderia', 'agronomia', 'pastoreo')

    for i in range(n):
        numero = (i + 1)
        nombre = random.choice(nombres)
        tipo = random.randint(0, 14)
        importe = random.uniform(100, 10000)
        personal = random.randint(1, 100)
        # Se crea el servicio
        parcial = Servicios(numero, nombre, tipo, importe, personal)

        vec.append(parcial)
    return vec
