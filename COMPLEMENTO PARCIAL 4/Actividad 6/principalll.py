"""Una concesionaria de autos solicita un programa para gestionar sus ventas. Por cada Venta se conoce el nombre
del cliente, el tipo de venta (un valor entre 0 y 3 incluido), marca de auto (un valor entre 1 y 15), la cantidad
de cuotas pagas, el monto total del plan. A través de un menú de opciones, realizar los siguientes puntos:

1 - Cargar un vector con n Ventas, creando todas las validaciones que considere necesarias, la carga puede ser manual,
    automática, o bien puede implementar ambas. El arreglo debe generarse de tal manera que el mismo siempre se encuentre
    ordenado por el nombre del cliente
2 - Mostrar el contenido del arreglo a razón de un registro por línea
3 - Buscar un cliente con el nombre nom (nom valor ingresado por parámetro). Si existe incrementar la cantidad de
    cuotas en un valor x (donde x se lee desde teclado) y mostrar los datos. En caso de no existir indicar con un mensaje
4 - A partir del arreglo, genere una matriz por cada tipo de venta y marca de auto, cada celda contendrá el monto
    acumulado total. (Un total de 60 contadores). Muestre de la matriz solo los valores mayores a cero
5 - A partir de arreglo, genere un archivo binario con todas la ventas cuyo monto total facturado sean mayor a un
    valor num (num se ingresa desde teclado) y que el tipo de venta no sea 2. Muestre el archivo binario a razón de un
    registro por línea, al final del listado indique cual fue el monto promedio facturado para dichos clientes
6 - A partir del arreglo, para un rango de marca de auto, donde los extremos del rango se ingresan por teclado,
    determinar cual es la cantidad de cuotas pagas que se tienen y cual es el porcentaje que dichas cuotas representan
    sobre el total de cuotas pagas."""

# importaciones
import os
import pickle
import random


# Se construye el arreglo.
class Venta:
    def __init__(self, nombre, venta, marca, cuotas, monto):
        self.nombre = nombre  # CADENA
        self.venta = venta  # 0-3
        self.marca = marca  # 1-15
        self.cuotas = cuotas  # INT
        self.monto = monto  # FLOAT

    # Se imprime el arreglo.
    def __str__(self):
        res = ''
        res += 'Nombre: ' + str(self.nombre)
        res += ' - Tipo de venta: ' + str(self.venta)
        res += ' - Marca de auto: ' + str(self.marca)
        res += ' - Cantidad de cuotas: ' + str(self.cuotas)
        res += ' - Monto total del plan: ' + str(self.monto)
        return res


# PRINCIPAL
def menu_opciones():
    print('MENU DE OPCIONES:\n'
          '----------------------------\n'
          '1 - Cargar datos.\n'
          '2 - Mostrar datos.\n'
          '3 - Buscar venta e incrementar cuotas.\n'
          '4 - Generar matriz de conteo.\n'
          '5 - Generar archivo.\n'
          '6 - \n'
          '7 - SALIR\n')


# PRINCIPAL
def validacion_eleccion():
    print('~' * 140)
    menu_opciones()
    eleccion = int(input('Ingrese la opcion que desee elegir: '))
    print('~' * 140)
    while eleccion <= 0 or eleccion > 7:
        print('Error la opcion ingresada no es correcta, por favor ingrese nuevamente.')
        print('~' * 140)
        menu_opciones()
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
    return eleccion


# PUNTO 1
def carga_De_Datos(vec):
    # Tupla de nombres
    nombres = ('Argo', 'Punto', 'Linea', 'Cronos', 'Palio', 'Fiat 500', 'Toro')
    # Validacion de cantidad de datos que quiere cargar
    n = validacion_N()
    for i in range(n):
        nombre = random.choice(nombres)
        venta = random.randint(0, 3)
        marca = random.randint(1, 15)
        cuotas = random.randint(1, 60)
        monto = round(random.uniform(100000, 3000000), 2)

        # Se crea el registro
        registro = Venta(nombre, venta, marca, cuotas, monto)

        # Se hace la insercion ordenada por nombre
        add_in_orderBB(vec, registro)
    print('Carga de datos realizada con exito...')


def validacion_N():
    n = int(input('Ingrese la cantidad de datos que desee cargar: '))
    while n <= 0:
        print('Error el numero debe ser mayor a cero. Por favor intente nuevamente.')
        n = int(input('Ingrese la cantidad de datos que desee cargar: '))
    return n


def add_in_orderBB(vec, registro):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].nombre == registro.nombre:
            pos = c
            break
        if registro.nombre < vec[c].nombre:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [registro]


# PUNTO 2
def mostrar_datos(vec):
    for i in range(len(vec)):
        print(vec[i])


# PUNTO 3
def buscar_venta(vec):
    nom = input('Ingrese el nombre que desea buscar en el vector de registros: ')
    t = busqueda_BinariaID(vec, nom)
    if t >= 0:
        print('Venta encontrada !')
        x = validacion_cuotas(vec[t])
        vec[t].cuotas = x
        print(vec[t])
    else:
        print('No se encontro ninguna venta con ese nombre.')


def busqueda_BinariaID(vec, x):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if x == vec[c].nombre:
            return c
        if x < vec[c].nombre:
            der = c - 1
        else:
            izq = c + 1
    return - 1


def validacion_cuotas(registro):
    x = int(input('Ingrese el numero de cuotas que desee incrementar la venta, debe ser mayor a '
                  + str(registro.cuotas) + ':'))
    while x <= registro.cuotas:
        print('Error el numero de cuotas debe ser mayor al que ya existia.(' + str(registro.cuotas) + ')')
        x = int(input('Ingrese el numero de cuotas que desee incrementar la venta, debe ser mayor a '
                      + str(registro.cuotas) + ':'))
    return x


# PUNTO 4
def generar_matriz(vec):
    mat = [[0] * 15 for _ in range(4)]  # 4x15        primero de columnas despues de filas
    for i in range(len(vec)):
        fila = vec[i].venta
        columna = vec[i].marca - 1
        mat[fila][columna] += 1

    # Mostrar matriz

    for i in range(len(mat)):  # Fila
        for j in range(len(mat[i])):  # Columna
            if mat[i][j] != 0:
                print('Tipo venta: ', str(i), 'Marca: ', str(j), '---->', mat[i][j])


# PUNTO 5
def generar_Archivo(vec):
    nombre_archivo = 'Ventas.dat'
    m = open(nombre_archivo, 'wb')
    x = validacion_Monto()
    ban = False
    for i in range(len(vec)):
        if vec[i].venta != 2 and vec[i].monto > x:
            pickle.dump(vec[i], m)
            ban = True
    m.close()
    if ban:
        print('Carga de datos en archivo realizada con exito.')
    else:
        print('No se cargaron datos, porque no cumplian las condiciones.')
    print('-' * 140)
    mostrar_archivo(nombre_archivo)


def validacion_Monto():
    x = float(input('Ingrese el monto de referencia para la carga de datos en el archivo: '))
    while x < 100000:
        print('Error el monto debe ser mayor a 100000')
        x = float(input('Ingrese el monto de referencia para la carga de datos en el archivo: '))
    return x


def mostrar_archivo(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print('El archivo no existe.')
    else:
        facturado = 0
        total_clientes = 0
        m = open(nombre_archivo, 'rb')
        t = os.path.getsize(nombre_archivo)  # Se guarda el tamaño del archivo
        while m.tell() < t:
            ven = pickle.load(m)
            print(ven)
            facturado += ven.monto
            total_clientes += 1
        m.close()
        print('-' * 50)
        print('promedio facturado por estos clientes: ', promedio(facturado, total_clientes), '%')


def promedio(total, clientes):
    return round(total / clientes, 2)


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tPARCIAL 4')
    eleccion = 0
    vec = []
    while eleccion != 7:
        eleccion = validacion_eleccion()
        if eleccion == 7:
            print('FIN DEL PROGRAMA')
            break
        elif eleccion == 1:
            carga_De_Datos(vec)
        elif len(vec) != 0:
            if eleccion == 2:
                mostrar_datos(vec)
            elif eleccion == 3:
                buscar_venta(vec)
            elif eleccion == 4:
                generar_matriz(vec)
            elif eleccion == 5:
                generar_Archivo(vec)
            elif eleccion == 6:
                pass
        else:
            print('Todavia no hay datos cargados en el vector de registros.')


if __name__ == '__main__':
    principal()
