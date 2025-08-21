"""Una empresa de producciones cinematográficas mantiene información sobre las distintas películas que tiene en desarrollo. Por cada
película se registran los datos siguientes: número de identificación de la película (un número entero), título (una cadena), importe
invertido en su producción, tipo de película (un valor entre 0 y 9 incluidos, de la forma 0: acción, 1: comedia, 2: drama, etc.) y un
número para identificar el pais de origen de la película (un número entero entre 0 y 19 incluidos) Se pide definir un tipo registro
Pelicula con los campos que se indicaron, y un programa completo con menú de opciones para hacer lo siguiente:
1- Cargar los datos de n registros de tipo Pelicula en un arreglo de registros (cargue n por teclado). Puede cargar los datos
    manualmente, o puede generarlos aleatoriamente. El arreglo debe crearse de forma que siempre quede ordenado de menor a mayor,
    según el título de las películas.
2- Mostrar el arreglo creado en el punto 1, a razón de un registro por línea.
3 - Buscar en el arreglo creado en el punto 1 un registro en el cual el titulo de la pelicula sea igual a nom (cargar nom por teclado). Si
    existe, mostrar por pantalla los datos, previamente modicar el importe con un valor imp (cargar imp por teclado). Si no existe,
    informar con un mensaje. La busqueda debe detenerse al encontrar el primer registro que coincida con el titulo
4- A partir del arreglo, crear un archivo de registros en el cual se copien los datos de todas las películas cuyo pais de origen no sea el
    10 y cuyo importe invertido sea menor a un valor x que se carga por teclado.
5- Mostrar el archivo creado en el punto 3, a razón de un registro por línea en la pantalla.
6- Buscar en el arreglo creado en el punto 1 un registro en el cual el número de identificación de la película sea igual a num (cargar
    num por teclado). Si existe, mostrar por pantalla todos los datos de ese registro. Si no existe, informar con un mensaje. La búsqueda
    debe detenerse al encontrar el primer registro que coincida con el patrón pedido.
7- Usando el arreglo creado en el punto 1, determine la cantidad de películas de cada posible tipo por cada posible pais de origen (o
    sea, 10 * 20 = 200 contadores en una matriz de conteo). Muestre sólo los resultados que sean diferentes de 0."""
import os
import pickle
import random


class Peliculas:
    def __init__(self, identificacion, titulo, importe, tipo, pais):
        self.identificacion = identificacion
        self.titulo = titulo
        self.importe = importe
        self.tipo = tipo
        self.pais = pais

    def __str__(self):
        res = ''
        res += 'Identificacion: ' + str(self.identificacion)
        res += '- Titulo: ' + str(self.titulo)
        res += '- Importe: ' + str(self.importe)
        res += '- Tipo: ' + str(self.tipo)
        res += '- Pais: ' + str(self.pais)
        return res


# PUNTO 1
def carga_De_Datos(vec):
    n = int(input('Ingrese la cantidad de peliculas que desee cargar: '))
    titulos = ('cars', 'shrek', 'batman', 'superman')
    for i in range(n):
        identificacion = i + 1
        titulo = random.choice(titulos)
        importe = round(random.uniform(1000, 10000), 2)
        tipo = random.randint(0, 9)
        pais = random.randint(0, 19)

        parcial = Peliculas(identificacion, titulo, importe, tipo, pais)
        add_in_orderBB(vec, parcial)


def add_in_orderBB(vec, numero):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].titulo == numero.titulo:
            pos = c
            break
        if numero.titulo < vec[c].titulo:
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


def busqueda_Secuencial(vec, nombre):
    for i in range(len(vec)):
        if nombre == vec[i].titulo:
            return i
    return -1


def busqueda_modificacion(vec):
    nom = input('Ingrese el nombre que desee buscar en el arreglo de datos: ')
    t = busqueda_Secuencial(vec, nom)
    if t >= 0:
        imp = float(input('Pelicula encontrada, ingrese el importe que desee modificar: '))
        vec[t].importe = imp
        print(vec[t])
    else:
        print('El nombre que ingreso no pertenece a ninguna pelicula.')


def carga_Archivo(vec, nombre_archivo):
    x = float(input('Ingrese el precio maximo de carga de peliculas en el archivo: '))
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].pais != 10 and vec[i].importe < x:
            pickle.dump(vec[i], m)
    m.close()


def muestra_Archivo(nombre_archivo):
    m = open(nombre_archivo, 'rb')
    t = os.path.getsize(nombre_archivo)
    while m.tell() < t:
        hola = pickle.load(m)
        print(hola)
    m.close()


def busqueda_SecuencialID(vec, numero):
    for i in range(len(vec)):
        if numero == vec[i].identificacion:
            return i
    return -1


def busqueda_y_Muestra(vec):
    num = int(input('Ingrese el numero de identificacion que desee ingresar: '))
    t = busqueda_SecuencialID(vec, num)
    if t >= 0:
        print(vec[t])
    else:
        print('No se encontro ninguna pelicula con el numero de identificacion ingresado.')


def generar_matriz(vec):
    mat = [[0] * 10 for _ in range(20)]  # 10x20
    for i in range(len(vec)):
        tipo_t = vec[i].tipo
        tipo = vec[i].pais
        mat[tipo][tipo_t] += 1
    # Mostrar matriz

    for t in range(len(mat)):
        for j in range(len(mat[t])):
            if mat[t][j] != 0:
                print('Pais: ', str(t), 'Tipo de articulo: ', str(j), '---->', mat[t][j])


def principal():
    eleccion = 0
    vec = []
    nombre_archivo = 'Datos_por_Pais'
    while eleccion != 8:
        print('MENU DE OPCIONES\n'
              '----------------------------\n'
              '1 - Carga de datos.\n'
              '2 - Mostrar datos.\n'
              '3 - Busqueda y modificacion por titulo.\n'
              '4 - Crear archivo cpn condiciones.\n'
              '5 - Mostrar archivo del punto 4.\n'
              '6 - Busqueda en arreglo.\n'
              '7 - Generar matriz.\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        if eleccion == 1:
            carga_De_Datos(vec)
        elif eleccion == 2:
            mostrar_datos(vec)
        elif eleccion == 3:
            busqueda_modificacion(vec)
        elif eleccion == 4:
            carga_Archivo(vec, nombre_archivo)
        elif eleccion == 5:
            muestra_Archivo(nombre_archivo)
        elif eleccion == 6:
            busqueda_y_Muestra(vec)
        elif eleccion == 7:
            generar_matriz(vec)
        else:
            print('La opcion que ingreso es incorrecta')


if __name__ == '__main__':
    principal()
