"""Una empresa proveedora de servicios de TV e Internet solicita un programa para gestionar su facturación. Por cada cliente se define:
identificación, nombre del titular, tipo de cliente (un valor entre 0 y 8 inclusive), tipo de producto (un valor en 0 y 15 inclusive), monto
facturación mensual. A traves de un menu de opciones, realizar los siguientes puntos:
1 - Cargar un vector de n clientes, validando todos los posibles valores, la carga puede ser manual, automatica, o bien puede
    implementar ambas. El arreglo debe generarse de tal manera que el mismo siempre se encuentre ordenado por numero de
    identificacion
2 - Mostrar el contenido del vector a razon de un registro por linea
3 - Buscar un cliente con numero de identificacion X, donde X se carga por teclado. Si existe mostrar sus datos, caso contrario indicar
    con un mensaje.
4 - A partir del arreglo del punto 1, generar una matriz que contenga la cantiad de clientes por tipo de cliente y tipo de producto (135
    contadores). Muestre de dicha matriz solo los valores que sean mayor a cero
5 - A partir del arreglo, genere un archivo binario con todos los clientes que sean de un tipo X ingresado por parametro y que su tipo de
    producto no sean ni 2, 3 o 4. Muestre los registros de ese archivo y al final indique cual fue el total facturado para todos esos clientes
6 - A partir del arreglo, para un tipo de producto X que se ingresa por teclado informar cual fue el total facturado y que porcentaje
    representa sobre el total de clientes
"""

import os
import pickle
import random


# Se construye el arreglo.
class Cliente:
    def __init__(self, identificacion, nombre, cliente, producto, monto):
        self.identificacion = identificacion
        self.nombre = nombre
        self.cliente = cliente
        self.producto = producto
        self.monto = monto

    # Se imprime el arreglo.
    def __str__(self):
        res = ''
        res += 'Identidicacion: ' + str(self.identificacion)
        res += ' - Nombre: ' + str(self.nombre)
        res += ' - Cliente: ' + str(self.cliente)
        res += ' - Producto: ' + str(self.producto)
        res += ' - Monto: ' + str(self.monto)
        return res


# PUNTO 1
def carga_De_Datos(vec):
    n = int(input('Ingrese el numero de clientes que desee cargar: '))
    name = ('Juan', 'Pedro', 'Carlos', 'Jose')
    for i in range(n):
        identificacion = i + 1
        nombre = random.choice(name)
        cliente = random.randint(0, 8)
        producto = random.randint(0, 15)
        monto = random.randint(100, 10000)

        parcial = Cliente(identificacion, nombre, cliente, producto, monto)

        add_in_orderBB(vec, parcial)


def add_in_orderBB(vec, numero):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].identificacion == numero.identificacion:
            pos = c
            break
        if numero.identificacion < vec[c].identificacion:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [numero]


# PUNTO 2
def mostrar_datos(vec):
    for i in range(len(vec)):
        print(vec[i])


# PUNTO 3
def busquedaX(vec):
    x = validacionX()
    t = busqueda_BinariaID(vec, x)
    if t >= 0:
        print('Cliente encontrado')
        print(vec[t])
    else:
        print('Cliente no encontrado con el numero de identificacion ' + str(x))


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


def validacionX():
    x = int(input('Ingrese el numero de identificacion a buscar: '))
    while x <= 0:
        print('Error el numero debe ser mayor a 0.')
        x = int(input('Ingrese el numero de identificacion a buscar: '))
    return x


def generacion_Matriz(vec):
    mat = [[0] * 9 for _ in range(16)]  # 9x16
    for i in range(len(vec)):
        tipo_t = vec[i].cliente
        tipo = vec[i].producto
        mat[tipo][tipo_t] += 1
    # Mostrar matriz

    for t in range(len(mat)):
        for j in range(len(mat[t])):
            if mat[t][j] != 0:
                print('tipo de cliente: ', str(j), '| tipo de producto: ', str(t), '---->', mat[t][j])


def cargar_Archivo(vec):
    nombre_archivo = 'registros5'
    x = validacion_cliente()
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].producto != 2 and vec[i].producto != 3 and vec[i].producto != 4 and vec[i].cliente == x:
            pickle.dump(vec[i], m)
    m.close()
    print('Los datos que se cargaron son: ')
    mostrar_archivo(nombre_archivo)


def validacion_cliente():
    x = int(input('Ingrese el tipo de cliente(0-8): '))
    while 0 > x > 8:
        print('Error el numero debe estar en el rango comprendido entre 0 y 15.')
        x = int(input('Ingrese el tipo de cliente(0-8): '))
    return x


def mostrar_archivo(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print('El archivo no existe.')
    else:
        m = open(nombre_archivo, 'rb')
        t = os.path.getsize(nombre_archivo)
        acumulador = 0
        while m.tell() < t:
            hola = pickle.load(m)
            print(hola)
            acumulador += hola.monto
        m.close()
        print('-' * 140)
        print('El monto total es: ', acumulador)


def total_facturado(vec):
    x = validacion_cliente()
    totalx = 0
    acumulador_total = 0
    for i in range(len(vec)):
        acumulador_total += vec[i].monto
        if vec[i].cliente == x:
            totalx += vec[i].monto
    print('Total facturado para el tipo de cliente ' + str(x) + '\t', totalx, '$')
    print('Porcentaje que representa respecto al monto total \n' + str(acumulador_total) +
          'de clientes: ', round(porcentaje(acumulador_total, totalx), 2), '%')


def porcentaje(total, monto):
    return (monto * 100) / total


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tPARCIAL 4')
    eleccion = 0
    vec = []
    while eleccion != 7:
        print('~' * 140)
        print('MENU DE OPCIONES:\n'
              '----------------------------\n'
              '1 - Cargar datos.\n'
              '2 - Mostrar datos.\n'
              '3 - Busqueda con ID.\n'
              '4 - Generar matriz.\n'
              '5 - Cargar archivo binario.\n'
              '6 - Montos totales\n'
              '7 - SALIR\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
        if eleccion == 7:
            print('FIN DEL PROGRAMA')
            break

        elif eleccion == 1:
            carga_De_Datos(vec)
        elif eleccion == 2:
            mostrar_datos(vec)
        elif eleccion == 3:
            busquedaX(vec)
        elif eleccion == 4:
            generacion_Matriz(vec)
        elif eleccion == 5:
            cargar_Archivo(vec)
        elif eleccion == 6:
            total_facturado(vec)
        else:
            print('La opcion que eligio no es correcta, por favor ingrese nuevamente su eleccion.')


if __name__ == '__main__':
    principal()
