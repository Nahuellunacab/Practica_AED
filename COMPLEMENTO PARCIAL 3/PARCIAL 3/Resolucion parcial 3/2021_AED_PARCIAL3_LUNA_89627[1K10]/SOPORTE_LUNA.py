import random

#EL NOMBRE DE LA CLASE DEBERIA SER EN SINGULAR
class Juegos:
    def __init__(self, identificacion, nombre, precio, edad, sector):
        self.id = identificacion
        self.nombre = nombre
        self.precio = precio
        self.edad = edad
        self.sector = sector

#OK
def to_string(arreglo):
    res = ''
    res += '\n Numero ID: ' + str(arreglo.id)
    res += ' - Nombre: ' + str(arreglo.nombre)
#OK
    res += ' - Precio: ' + str(round(arreglo.precio, 2)) + ' $'
    res += ' - Edad minima: ' + str(arreglo.edad) + ' Años'
    res += ' - Sector: ' + str(arreglo.sector)
    return res


# menu de opciones.
def menuOpciones():
#OK
    print('MENU DE OPCIONES:')
    print('1- Carga de datos.\n'
          '2- Mostrar datos cargados.\n'
          '3- Cantidad de juegos por sector.\n'
          '4- Juegos con mayor edad.\n'
          '5- Busqueda especifica.\n'
          '6- Salir.\n')


def validacionPositivo():
#OK
    n = int(input('Ingrese el numero de juegos que deseea cargar:'))
    while n <= 0:
        print('ERROR, El numero que ingrese debe ser mayor a 0.')
        n = int(input('Ingrese el numero de juegos que deseea cargar'))
    return n


def cargaAutomatica(n, vector):
#OK
    names = ('mambo', 'martillo', 'sillas voladoras', 'paseo terrorifico', 'el gusano', 'autos chocadores')

#CARGA UNO MAS DE LO QUE EL USUARIO ELIGIO
    for i in range(n + 1):
#OK
        numero = random.randint(1, 100)
        nombre = random.choice(names)
#OK
        precio = random.uniform(100, 5000)
        edad = random.randint(5, 18)
#OK
        sector = random.randint(0, 7)

        # Agregamos los datos al vector
#OK
        parcial = Juegos(numero, nombre, precio, edad, sector)

#OK
        vector.append(parcial)

#OK
    return vector


# Busqueda de nombres en el registro
def busquedaNombres(v, x):
    for i in range(len(v)):
        if x == v[i].nombre:
            return True
    return False


def ordenPorID(vec):
    n = len(vec)
#OK
    for i in range(n - 1):
#OK
        for j in range(i + 1, n):
#OK
            if vec[i].id > vec[j].id:
#OK
                vec[i], vec[j] = vec[j], vec[i]


#OK
def conteoPorSector(vec):
#OK
    cont = [0] * 8
#OK
    for i in range(len(vec) - 1):
#OK
        cont[vec[i].sector] += 1
#OK
    return cont


def mostrarVectorConteo(vec):
#OK
    cont = conteoPorSector(vec)
#OK
    for i in range(5):
#OK
        print('Sector', (i + 1), ': ', cont[i])


def edadMayor(vec):
#OK
    mayor = vec[0].edad
#TIENE QUE RECORRER TODOS LOS REGISTROS
    for i in range(len(vec) - 1):
#OK
        if mayor < vec[i].edad:
#OK
            mayor = vec[i].edad
#OK
    return mayor
