# importaciones
import os
import pickle
import random


# -------------------------------------------MENU Y OPCIONES------------------------------------------------------------
# PRINCIPAL
def menu_opciones():
    print('MENU DE OPCIONES:\n'
          '----------------------------\n'
          '1 - Cargar datos.\n'
          '2 - Mostrar datos.\n'
          '3 - Busqueda por nombre.\n'
          '4 - Crear y cargar datos en archivo.\n'
          '5 - Mostrar archivo.\n'
          '6 - SALIR\n')


# PRINCIPAL
def validacion_eleccion():
    print('~' * 140)
    menu_opciones()
    eleccion = int(input('Ingrese la opcion que desee elegir: '))
    print('~' * 140)
    while eleccion <= 0 or eleccion > 6:
        print('Error la opcion ingresada no es correcta, por favor ingrese nuevamente.')
        print('~' * 140)
        menu_opciones()
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
    return eleccion


# ----------------------------------------------ARREGLO-----------------------------------------------------------------
class Juguete:
    def __init__(self, codigo, nombre, costo, juguete, material):
        self.codigo = codigo  # INT
        self.nombre = nombre  # CADENA
        self.costo = costo  # FLOAT
        self.juguete = juguete  # 0-7
        self.material = material  # 0-15

    # Se imprime el arreglo.
    def __str__(self):
        res = ''
        res += 'Codigo identificacion: ' + str(self.codigo)
        res += ' - Nombre: ' + str(self.nombre)
        res += ' - Costo: ' + str(self.costo) + ' $'
        res += ' - Tipo de juguete: ' + str(self.juguete)
        res += ' - Tipo de material: ' + str(self.material)
        return res


# ----------------------------------------------PUNTO 1-----------------------------------------------------------------
# PUNTO 1
def carga_De_Datos(vec, n):
    nombres = ('Oso', 'Woody', 'Barny', 'Winnie pooh', 'Bicicleta', 'Tren', 'Muñeca', 'Pelota',
               'Avion', 'Caballito', 'Autito', 'Bateria', 'Elefante', 'Soldaditos', 'Pistola', 'Metralladora',
               'Granada', 'Binoculares')
    # Se cargan los datos en un registro
    for i in range(n):
        codigo = i + 1
        nombre = random.choice(nombres)
        costo = round(random.uniform(100, 1000), 2)
        juguete = random.randint(0, 7)
        material = random.randint(0, 15)

        # Se cargan los datos en el registro
        registro = Juguete(codigo, nombre, costo, juguete, material)

        # Se cargan los datos en forma ordenada en el vector de registros.
        add_in_orderBB(vec, registro)

    print('Carga realizada con exito...')


# Insercion ordenada por costo
def add_in_orderBB(vec, registro):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].costo == registro.costo:
            pos = c
            break
        if registro.costo < vec[c].costo:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [registro]


# VALIDACION DE CARGA DE DATOS
def validacion_N():
    n = int(input('Ingrese la cantidad de datos que desee cargar: '))
    while n <= 0:
        print('Error el numero debe ser mayor a cero. Por favor intente nuevamente.')
        n = int(input('Ingrese la cantidad de datos que desee cargar: '))
    return n


# ----------------------------------------------PUNTO 2-----------------------------------------------------------------
# PUNTO 2
def mostrar_datos(vec):
    for i in range(len(vec)):
        if vec[i].material == 1 or vec[i].material == 5 or vec[i].material == 6:
            print(vec[i])


# ----------------------------------------------PUNTO 3-----------------------------------------------------------------
def busqueda_Por_Nombre(vec, nom):
    t = busqueda_Secuencial(vec, nom)
    if t >= 0:
        print('Juguete encontrado.')
        j = ''
        j += 'codigo identificacion: ' + str(vec[t].codigo)
        j += ' - Costo: ' + str(vec[t].costo)
        j += ' - Tipo de juguete: ' + str(vec[t].juguete)
        print(j)
    else:
        print('No se encontro ningun juguete con ese nombre.')


# Busqueda secuencial por nombre
def busqueda_Secuencial(vec, nombre):
    for i in range(len(vec)):
        if nombre == vec[i].nombre:
            return i
    return -1


# ----------------------------------------------PUNTO 4-----------------------------------------------------------------
def crear_Archivo(vec, x, nombre_archivo):
    #  Se crea el archivo.
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].juguete == 4 or vec[i].juguete == 6 and vec[i].costo > x:
            pickle.dump(vec[i], m)
    # Se cierra el archivo
    m.close()
    print('Carga realizada con exito...')


def validacion_x():
    x = float(input('Ingrese el costo minimo para la carga de registros: '))
    while x <= 0:
        print('Error el numero ingresado debe ser mayor a 0.')
        x = float(input('Ingrese el costo minimo para la carga de registros: '))
    return x


# ----------------------------------------------PUNTO 5-----------------------------------------------------------------
def mostrar_Archivo(nombre_archivo, t):
    # Se verifica si el archivo existe.
    if not os.path.exists(nombre_archivo):
        print('El archivo no existe.')
    else:
        bandera = False
        m = open(nombre_archivo, 'rb')

        # Se guarda en tam el tamaño del archivo
        tam = os.path.getsize(nombre_archivo)

        # Se va recorriendo el archivo mientras el file pointer sea menor a tam
        while m.tell() < tam:
            # Se deserealiza el registro
            jug = pickle.load(m)
            if jug.material < t:
                print(jug)
                bandera = True
        # Se cierra el archivo
        m.close()
        if not bandera:
            print('No se encontraron registros que cumplan con las condiciones establecidas.')


def validacion_t():
    t = int(input('Ingrese el tipo de material (0-15): '))
    while t < 0 or t > 15:
        print('ERROR el numero que ingrese debe estar entre 0 y 15')
        t = int(input('Ingrese el tipo de material (0-15): '))
    return t
