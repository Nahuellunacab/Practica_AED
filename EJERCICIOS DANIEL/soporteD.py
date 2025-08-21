import os
import pickle
import random


class Tour:
    def __init__(self, identificacion, titulo, descripcion, importe, pasajeros):
        self.identificacion = identificacion
        self.titulo = titulo
        self.descripcion = descripcion
        self.importe = importe
        self.pasajeros = pasajeros

    def __str__(self):
        res = 'Numero ID: ' + str(self.identificacion)
        res += '---Titulo: ' + str(self.titulo)
        res += '---Descripcion: ' + str(self.descripcion)
        res += '---Importe: ' + str(self.importe)
        res += '---Cantidad de pasajeros: ' + str(self.pasajeros)

        return res


def menu_opciones():
    print('MENU DE OPCIONES:\n'
          '----------------------------\n'
          '1 - Cargar datos.\n'
          '2 - Mostrar datos.\n'
          '3 - Generar archivo binario.\n'
          '4 - Mostrar archivo binario.\n'
          '5 - Determinar existencia de un arreglo.\n'
          '6 - .\n'
          '7 - .\n'
          '8 - SALIR.\n')


def validar_e():
    menu_opciones()
    eleccion = int(input('Ingrese un numero de opcion: '))
    while eleccion > 8 or eleccion < 1:
        print('ERROR, numero de eleccion no valido, intente nuevamente.')
        menu_opciones()
        eleccion = int(input('Ingrese un numero de opcion: '))
    return eleccion


# ----------------------------------------------------------------------------------------------------------------------

def validar_carga_datos():
    cant = int(input('Ingrese la cantidad de datos que desee cargar: '))
    while cant <= 0:
        print('ERROR el numero debe ser positivo mayor a cero, intente nuevamente...')
        cant = int(input('Ingrese la cantidad de datos que desee cargar: '))
    return cant


def carga_registros(vec, n):
    t = ('isla', 'los mogotes', 'puente del inca', 'la triple frontera', 'barco pirata')
    d = ('verano.', 'otoño.', 'invierno.', 'primavera.')
    for i in range(n):
        codigo = random.randint(1, 100)
        nombre = random.choice(t)
        descripcion = random.choice(d)
        importe = round(random.uniform(1000, 10000), 2)
        pasajeros = random.randint(5, 30)

        parcial = Tour(codigo, nombre, descripcion, importe, pasajeros)

        add_in_orderBB(vec, parcial)


def add_in_orderBB(vec, registro):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].identificacion == registro.identificacion:
            pos = c
            break
        if registro.identificacion < vec[c].identificacion:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [registro]


# ----------------------------------------------------------------------------------------------------------------------
def mostrar_vector_registros(vec):
    for i in vec:
        print('-' * 100)
        print(i)
    print('-' * 100)


# ----------------------------------------------------------------------------------------------------------------------
def generar_archivo_binario(p, vec, nombre):
    m = open(nombre, 'wb')
    for i in vec:
        if i.importe < p:
            pickle.dump(i, m)
    m.close()


# ----------------------------------------------------------------------------------------------------------------------
def mostrar_archivo(nombre):
    if not os.path.exists(nombre):
        print('El archivo no existe...')
    else:
        total = 0
        m = open(nombre, 'rb')
        t = os.path.getsize(nombre)

        while m.tell() < t:
            print(pickle.load(m))
            total += 1
        print('El total de tours mostrado es: ', total)
        m.close()


def validar_p():
    p = float(input('Ingrese el monto que desee que sea el mayor de los que se carguen al archivo: '))
    while p <= 0:
        print('ERROR, el numero debe ser positivo mayor a cero, intente nuevamente...')
        p = float(input('Ingrese el monto que desee que sea el mayor de los que se carguen al archivo: '))
    return p


# ----------------------------------------------------------------------------------------------------------------------

def validar_cod():
    cod = int(input('Ingrese el numero de codigo que desee buscar: '))
    while cod < 0:
        print('ERROR, el numero ingresado debe ser mayor a 0, por favor ingrese nuevamente...')
        cod = int(input('Ingrese el numero de codigo que desee buscar: '))
    return cod


def busqueda_BinariaID(vec, x):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if x == vec[c].identificacion:
            return c
        if x < vec[c].identificacion:
            der = c - 1
        else:
            izq = c + 1
    return - 1
