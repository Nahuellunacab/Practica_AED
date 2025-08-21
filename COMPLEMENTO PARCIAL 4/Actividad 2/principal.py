"""Una empresa de venta de artículos deportivos mantiene información sobre los distintos artículos que tiene a la venta.
Por cada artículo se registran los datos siguientes: número de identificación (un entero), nombre del artículo (una
cadena), precio de venta, pais de origen del artículo (un valor entre 0 y 19 incluidos, por ejemplo: 0: Argentina, 1: Brasil,
etc.) y tipo de artículo (un número entero entre 0 y 29 incluidos, para indicar (por ejemplo): 0: remera, 1: pelota, etc.) Se
pide definir un tipo registro Vehículo con los campos que se indicaron, y un programa completo con menú de opciones
para hacer lo siguiente:
1- Cargar los datos de n registros de tipo Artículo en un arreglo de registros (cargue n por teclado). Puede cargar los
    datos manualmente, o puede generarlos aleatoriamente. El arreglo debe crearse de forma que siempre quede
    ordenado de menor a mayor, según el número de identificación de los artículos, y para hacer esto debe aplicar el
    algoritmo de inserción ordenada con búsqueda binaria. Se considerará directamente incorrecta la solución basada
    en cargar el arreglo completo y ordenarlo al final, o aplicar el algoritmo de inserción ordenada pero con búsqueda
    secuencial.
2- Mostrar el arreglo creado en el punto 1, a razón de un registro por línea.
3- A partir del arreglo, crear un archivo de registros en el cual se copien los datos de todos los registros cuyo precio
    sea mayor al precio promedio de 'todo' el arreglo.
4- Mostrar el archivo creado en el punto 3, a razón de un registro por línea en la pantalla.
5- Buscar en el arreglo creado en el punto 1 un registro en el cual el nombre del artículo sea igual a nom (cargar nom
    por teclado). Si existe, mostrar por pantalla todos los datos de ese registro. Si no existe, informar con un mensaje.
    La búsqueda debe detenerse al encontrar el primer registro que coincida con el patrón pedido.
6- Usando el arreglo creado en el punto 1, determine la cantidad de artículos de cada posible pais de origen por cada
    posible tipo (o sea, 20 * 30 = 600 contadores en una matriz de conteo). Muestre sólo los resultados diferentes de 0."""
import os
import pickle
import random


class Articulo:
    def __init__(self, identificacion, nombre, precio, pais, tipo):
        self.identificacion = identificacion
        self.nombre = nombre
        self.precio = precio
        self.pais = pais
        self.tipo = tipo

    def __str__(self):
        res = ''
        res += 'Identificacion: ' + str(self.identificacion)
        res += '- Nombre: ' + str(self.nombre)
        res += '- Precio: ' + str(self.precio)
        res += '- Pais: ' + str(self.pais)
        res += '- Tipo: ' + str(self.tipo)
        return res


# PUNTO 1
def carga_De_Datos(vec):
    n = int(input('Ingrese el numero de articulos que desee cargar: '))
    articulos = ('guantes', 'mancuernas', 'pelota', 'soga')
    for i in range(n):
        identificacion = i + 1
        nombre = random.choice(articulos)
        precio = round(random.uniform(1000, 10000), 2)
        pais = random.randint(0, 19)
        tipo = random.randint(0, 29)

        parcial = Articulo(identificacion, nombre, precio, pais, tipo)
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
def mostrar_vec(vec):
    for i in range(len(vec)):
        print(vec[i])


def promedio(vec):
    acumulador = 0
    for i in range(len(vec)):
        acumulador += vec[i].precio
    return round(acumulador / len(vec), 2)


# PUNTO 3
def carga_Archivo3(vec, nombre_archivo):
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].precio > promedio(vec):
            pickle.dump(vec[i], m)
    m.close()
    print('Carga realizada con exito !!!')


# punto 4
def mostrar_Archivo(nombre_archivo):
    m = open(nombre_archivo, 'rb')
    t = os.path.getsize(nombre_archivo)
    while m.tell() < t:
        hola = pickle.load(m)
        print(hola)
    m.close()


def busqueda_Secuencial(vec, nombre):
    for i in range(len(vec)):
        if nombre == vec[i].nombre:
            return i
    return -1


# PUNTO 5
def busqueda_Por_Nombre(vec):
    nom = input('Ingrese el nombre que desee buscar en el vector: ')
    t = busqueda_Secuencial(vec, nom)
    if t >= 0:
        print(vec[t])
    else:
        print('No se encontraron registros en el vector de datos con ese nombre.')


# PUNTO 6
def generacion_Matriz(vec):
    mat = [[0] * 20 for _ in range(30)]  # 20x30
    for i in range(len(vec)):
        tipo_t = vec[i].pais
        tipo = vec[i].tipo
        mat[tipo][tipo_t] += 1
    # Mostrar matriz

    for t in range(len(mat)):
        for j in range(len(mat[t])):
            if mat[t][j] != 0:
                print('tipo de articulo: ', str(t), 'Pais: ', str(j), '---->', mat[t][j])


def principal():
    eleccion = 0
    vec = []
    nombre_archivo = 'Mayor_Precios'
    while eleccion != 7:
        print('MENU DE OPCIONES\n'
              '-------------------------\n'
              '1 - Carga de datos.\n'
              '2 - Mostrar datos del vector.\n'
              '3 - Carga en archivo.\n'
              '4 - Mostrar archivo del punto 3.\n'
              '5 - Busqueda por nombre.\n'
              '6 - Generar matriz de conteo.\n'
              '7 - SALIR')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        if eleccion == 1:
            carga_De_Datos(vec)
        elif eleccion == 2:
            mostrar_vec(vec)
        elif eleccion == 3:
            carga_Archivo3(vec, nombre_archivo)
        elif eleccion == 4:
            mostrar_Archivo(nombre_archivo)
        elif eleccion == 5:
            busqueda_Por_Nombre(vec)
        elif eleccion == 6:
            generacion_Matriz(vec)
    pass


if __name__ == '__main__':
    principal()
