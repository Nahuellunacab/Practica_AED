"""
Una fábrica de muebles desea un programa para procesar los datos de los muebles que fabrica.
Para cada mueble se registran los siguientes datos: código de identificación (un entero),
nombre del mueble (una cadena), precio del mueble, tipo de mueble (un valor entre 0 y 9 por ejemplo:
0: Sillas 1: Mesas etc.) y tipo de materia prima usada para su fabricación (un valor entre 0 y 14 por
ejemplo: 0: Algarrobo 1: Roble, etc.). Se pide definir un tipo registro Mueble con los campos que se
indicaron, y un programa completo con menú de opciones para hacer lo siguiente:

1- Cargar los datos de n registros de tipo Mueble en un arreglo de registros (cargue n por teclado).
  Puede cargar los datos manualmente, o puede generarlos aleatoriamente (pero si hace carga manual,
  TODA la carga debe ser manual, y si la hace automática entonces TODA debe ser automática).
  El arreglo debe crearse de forma que siempre quede ordenado de mayor a menor, según el precio de los muebles, y para
  hacer esto debe aplicar el algoritmo de inserción ordenada con búsqueda binaria.
  Se considerará directamente incorrecta la solución basada en cargar el arreglo completo y ordenarlo al
  final, o aplicar el algoritmo de inserción ordenada pero con búsqueda secuencial.

2- Mostrar el vector completo a razón de un registro por línea.

3- Buscar en el arreglo creado en el punto 1 un registro en el cual el nombre del mueble sea igual a nom
  (cargar nom por teclado). Si existe, mostrar por pantalla todos los datos de ese registro. Si no existe,
  informar con un mensaje. La búsqueda debe detenerse al encontrar el primer registro que coincida con el patrón pedido.

4- Usando el arreglo creado en el punto 1, determine la cantidad de muebles de cada posible tipo de
  mueble por cada posible tipo de materia prima usada para su fabricación (o sea, 10 * 15 contadores en una matriz de
  conteo). Muestre sólo los resultados que sean distintos de cero.

5- A partir del arreglo creado en el punto 1, crear un archivo de registros en el cual se copien los
  datos de todos los registros cuyo tipo de materia prima usada para la fabricación del mueble sea 4 o 5.

6- A partir del archivo creado en el punto 4, mostrar los registros cuyo precio sea superior a un valor p,
  que debe ser ingresado por teclado. Mostrar a razón de un registro por línea en la pantalla.
"""

# importaciones
import os
import pickle
import random


# Se construye el arreglo.
class Mueble:
    def __init__(self, identificacion, nombre, precio, tipo_mueble, tipo_materia):
        self.identificacion = identificacion  # Un entero
        self.nombre = nombre  # Una cadena
        self.precio = precio  # Float
        self.tipo_mueble = tipo_mueble  # 0 a 9
        self.tipo_materia = tipo_materia  # 0 a 14

    # Se imprime el arreglo.
    def __str__(self):
        res = ''
        res += 'Numero de identificacion: ' + str(self.identificacion)
        res += ' - Nombre: ' + str(self.nombre)
        res += ' - Precio: ' + str(self.precio) + '$'
        res += ' - Tipo de mueble: ' + str(self.tipo_mueble)
        res += ' - Tipo de materia prima: ' + str(self.tipo_materia)
        return res


# PUNTO 1
def carga_De_Datos(vec):
    n = validacion_N()
    for i in range(n):
        nom = ('Cama', 'Ropero', 'Silla', 'Mesa', 'Escritorio', 'Cama', 'Cucheta', 'Respaldo')
        identificacion = i + 1
        nombre = random.choice(nom)
        precio = round(random.uniform(100, 10000), 2)
        mueble = random.randint(0, 9)
        materia = random.randint(0, 14)

        # Se agrega los datos al vector de registros.
        parcial = Mueble(identificacion, nombre, precio, mueble, materia)
        add_in_orderBB(vec, parcial)
    print('Carga realizada con exito...')


def validacion_N():
    n = int(input('Ingrese la cantidad de datos que desee ingresar: '))
    while n <= 0:
        print('Error el numero debe ser mayor a 0.')
        n = int(input('Ingrese la cantidad de datos que desee ingresar: '))
    return n


def add_in_orderBB(vec, registro):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].precio == registro.precio:
            pos = c
            break
        if registro.precio > vec[c].precio:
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
def busqueda_Por_Nombre(vec):
    nom = input('Ingrese el tipo de nombre que desea buscar en el vector de registro: ')
    t = busqueda_Secuencial(vec, nom)
    if t >= 0:
        print('Arreglo encontrado:')
        print(vec[t])
    else:
        print('No se encontro ningun registro con el nombre ingresado.')


def busqueda_Secuencial(vec, nombre):
    for i in range(len(vec)):
        if nombre == vec[i].nombre:
            return i
    return -1


# PUNTO 4
def generar_matriz(vec):
    mat = [[0] * 15 for _ in range(10)]  # 10x15        primero de columnas despues de filas
    for i in range(len(vec)):
        fila = vec[i].tipo_mueble
        columna = vec[i].tipo_materia
        mat[fila][columna] += 1                     # Generacion correcta

    # Mostrar matriz

    for i in range(len(mat)):               # Fila
        for j in range(len(mat[i])):        # Columna
            if mat[i][j] != 0:
                print('Tipo mueble: ', str(i), 'Tipo de materia prima: ', str(j), '---->', mat[i][j])


# PUNTO 5
def cargar_Archivo(vec, nombre_archivo):
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].tipo_materia == 4 or vec[i].tipo_materia == 5:
            pickle.dump(vec[i], m)
    m.close()
    print('Datos cargados en el archivo con exito.')


# PUNTO 6
def mostrar_Archivo(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print('El archivo no existe.')
    else:
        precio = validacion_Precio()
        m = open(nombre_archivo, 'rb')
        t = os.path.getsize(nombre_archivo)
        while m.tell() < t:
            reg = pickle.load(m)
            if reg.precio > precio:
                print(reg)
        m.close()


def validacion_Precio():
    precio = float(input('Ingrese el precio de referencia para mostrar los datos: '))
    while precio <= 0:
        precio = float(input('Ingrese el precio de referencia para mostrar los datos: '))
        print('Error el numero ingresado debe ser mayor a 0')
    return precio


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tPARCIAL 4')
    eleccion = 0
    vec = []
    nombre_archivo = 'Archivo_punto5'
    while eleccion != 7:
        print('~' * 140)
        print('MENU DE OPCIONES:\n'
              '----------------------------\n'
              '1 - Carga de datos.\n'
              '2 - Mostrar datos.\n'
              '3 - Buscar por nombre.\n'
              '4 - Generar matriz de conteo.\n'
              '5 - Cargar datos en archivo.\n'
              '6 - Mostrar datos de archivo.\n'
              '7 - SALIR\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
        if eleccion == 7:
            print('FIN DEL PROGRAMA')
            break
        elif eleccion == 1:
            carga_De_Datos(vec)
        elif eleccion == 2:
            if len(vec) != 0:
                mostrar_datos(vec)
            else:
                print('Todavia no hay datos cargados en el registro.')
        elif eleccion == 3:
            if len(vec) != 0:
                busqueda_Por_Nombre(vec)
            else:
                print('Todavia no hay datos cargados en el registro.')
        elif eleccion == 4:
            if len(vec) != 0:
                generar_matriz(vec)
            else:
                print('Todavia no hay datos cargados en el registro.')
        elif eleccion == 5:
            if len(vec) != 0:
                cargar_Archivo(vec, nombre_archivo)
            else:
                print('Todavia no hay datos cargados en el registro.')
        elif eleccion == 6:
            if len(vec) != 0:
                mostrar_Archivo(nombre_archivo)
            else:
                print('Todavia no hay datos cargados en el registro.')
        else:
            print('La opcion que eligio no es correcta, por favor ingrese nuevamente su eleccion.')


if __name__ == '__main__':
    principal()
