import random


class Juegos:
    def __init__(self, identificacion, nombre, precio, edad, sector):
        self.id = identificacion
        self.nombre = nombre
        self.precio = precio
        self.edad = edad
        self.sector = sector


def to_string(arreglo):
    res = ''
    res += '\n Numero ID: ' + str(arreglo.id)
    res += ' - Nombre: ' + str(arreglo.nombre)
    res += ' - Precio: ' + str(round(arreglo.precio, 2)) + ' $'
    res += ' - Edad minima: ' + str(arreglo.edad) + ' Años'
    res += ' - Sector: ' + str(arreglo.sector)
    return res


# menu de opciones.
def menuOpciones():
    print('MENU DE OPCIONES:')
    print('1- Carga de datos.\n'
          '2- Mostrar datos cargados.\n'
          '3- Cantidad de juegos por sector.\n'
          '4- Juegos con mayor edad.\n'
          '5- Busqueda especifica.\n'
          '6- Salir.\n')


def validacionPositivo():
    n = int(input('Ingrese el numero de juegos que deseea cargar:'))
    while n <= 0:
        print('ERROR, El numero que ingrese debe ser mayor a 0.')
        n = int(input('Ingrese el numero de juegos que deseea cargar'))
    return n


def cargaAutomatica(n, vector):
    names = ('mambo', 'martillo', 'sillas voladoras', 'paseo terrorifico', 'el gusano', 'autos chocadores')

    for i in range(n + 1):
        numero = random.randint(1, 100)
        nombre = random.choice(names)
        precio = random.uniform(100, 5000)
        edad = random.randint(5, 18)
        sector = random.randint(0, 7)

        # Agregamos los datos al vector
        parcial = Juegos(numero, nombre, precio, edad, sector)

        vector.append(parcial)

    return vector


# Busqueda de nombres en el registro
def busquedaNombres(v, x):
    for i in range(len(v)):
        if x == v[i].nombre:
            return True
    return False


def ordenPorID(vec):
    n = len(vec)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if vec[i].id > vec[j].id:
                vec[i], vec[j] = vec[j], vec[i]


def conteoPorSector(vec):
    cont = [0] * 8
    for i in range(len(vec) - 1):
        cont[vec[i].sector] += 1
    return cont


def mostrarVectorConteo(vec):
    cont = conteoPorSector(vec)
    for i in range(5):
        print('Sector', (i + 1), ': ', cont[i])


def edadMayor(vec):
    mayor = vec[0].edad
    for i in range(len(vec) - 1):
        if mayor < vec[i].edad:
            mayor = vec[i].edad
    return mayor
