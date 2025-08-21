import os
import pickle


# ------------------------------------------MENU DE OPCIONES------------------------------------------------------------
def menu_opciones():
    print('MENU DE OPCIONES\n'
          '---------------------------------\n'
          '1 - Cargar y mostrar datos de canciones.\n'
          '2 - Cargar datos en vector con un idioma especifico.\n'
          '3 - Generar matriz de conteo.\n'
          '4 - Cantidad de temas por Genero.\n'
          '5 - Busqueda por titulo.\n'
          '6 - Generar archivo con temas de idioma especifico.\n'
          '7 - Verificar existencia de un archivo.\n'
          '8 - SALIR')


def validacion_eleccion():
    print('~' * 140)
    menu_opciones()
    eleccion = int(input('Ingrese la opcion que desee elegir: '))
    print('~' * 140)
    while eleccion <= 0 or eleccion > 8:
        print('Error la opcion ingresada no es correcta, por favor ingrese nuevamente.')
        print('~' * 140)
        menu_opciones()
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
    return eleccion


# ----------------------------------------------ARREGLO-----------------------------------------------------------------
class Tema:
    def __init__(self, nombre, genero, idioma):
        self.nombre = nombre
        self.genero = genero
        self.idioma = idioma

    def __str__(self):
        res = ''
        res += 'TITULO: ' + str(self.nombre)
        res += ' -|- GENERO: ' + asignacion_genero(self.genero)
        res += ' -|- IDIOMA: ' + asignacion_idioma(self.idioma)
        return res


# ----------------------------------------------PUNTO 1-----------------------------------------------------------------
def registro_archivo(archivo, vec):
    # En esta funcion se debe leer el archivo y guardarlo en un registo.
    # Primero comprobamos que el archivo exista.
    if not os.path.exists(archivo):
        print('El archivo, ', archivo, 'No existe')
        return
    else:
        # Abrimos el archivo
        m = open(archivo, 'rt')

        # interar linea por linea
        for linea in m:
            # Eliminamos las comas
            datos = linea.split(',')
            # Borramos el caracter de salto de linea en el ultimo campo
            if datos[2][-1] == '\n':
                datos[2] = datos[2][: -1]
            # creamos el registro de paises
            t = Tema(datos[0], int(datos[1]), int(datos[2]))

            # Aplicamos la funcion add in order con busqueda binaria
            add_in_order(vec, t)
    m.close()


# Insercion ordenada con busqueda secuencial
def add_in_order(vector, registro):
    n = len(vector)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vector[c].nombre == registro.nombre:
            pos = c
            break
        if registro.nombre < vector[c].nombre:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vector[pos:pos] = [registro]


def mostrar_tema(vec):
    for i in range(len(vec)):
        print(vec[i])
        print('_' * 140)


def asignacion_genero(numero):
    generos = ['Balada', 'Pop', 'Rock', 'Folclore', 'Electronica', 'Otros']
    return generos[numero]


def asignacion_idioma(numero):
    idiomas = ['Español', 'Ingles', 'Frances', 'Portugues', 'Otros']
    return idiomas[numero]


# ----------------------------------------------PUNTO 2-----------------------------------------------------------------
def validacion_n():
    n = int(input('Ingrese la cantidad de temas que quiere cargar en vector: '))
    print('\n')
    while n <= 0:
        print('Error, el numero que ingrese debe ser mayor a 0.')
        n = int(input('Ingrese la cantidad de temas que quiere cargar en vector: '))
        print('\n')
    return n


def validacion_i():
    print('0-Español, 1: Inglés, 2: Francés, 3: Portugués, 4:Otros\n')
    i = int(input('Ingrese el idioma que desee que se cargue: '))
    print('\n')
    while i < 0 or i > 4:
        print('Error, numero ingresado fuera de rango.')
        print('0-Español, 1: Inglés, 2: Francés, 3: Portugués, 4:Otros\n')
        i = int(input('Ingrese el idioma que desee que se cargue: '))
        print('\n')
    return i


def carga_datos_vector(vec, numero, idioma, vec2):
    for i in range(len(vec)):
        if idioma == vec[i].idioma:
            vec2.append(vec[i])
        if len(vec2) >= numero:
            break


def cantidad_datos_cargados(vec, numero):
    if len(vec) == numero:
        print('Se cargaron los ' + str(numero) + ' temas correctamente en el vector.')
    else:
        print('Solo se pudo cargar ' + str(len(vec)) + ' temas.')


# ----------------------------------------------PUNTO 3-----------------------------------------------------------------
def generar_matriz(vec):
    mat = [[0] * 5 for _ in range(6)]  # primero de columnas despues de filas
    for i in range(len(vec)):
        fila = vec[i].genero
        columna = vec[i].idioma
        mat[fila][columna] += 1
    return mat


def mostrar_matriz(mat):
    for i in range(len(mat)):  # Fila
        for j in range(len(mat[i])):  # Columna
            if mat[i][j] != 0:
                print('Genero: ', asignacion_genero(i), '\t\tIdioma: ', asignacion_idioma(j), 'Temas ---->', mat[i][j])


# ----------------------------------------------PUNTO 4-----------------------------------------------------------------
def validacion_g():
    print('0-Balada, 1-Pop, 2-Rock, 3-Folclore, 4-Electrónica, 5-Otros.')
    g = int(input('Ingrese el genero que desee ingresar: '))
    print('\n')
    while g < 0 or g > 5:
        print('Error, el numero ingresado esta fuera de rango.')
        print('0-Balada, 1-Pop, 2-Rock, 3-Folclore, 4-Electrónica, 5-Otros.')
        g = int(input('Ingrese el genero que desee ingresar: '))
        print('\n')
    return g


def cantidad_genero_matriz(matriz, genero):
    conteo = 0
    for i in range(len(matriz[genero])):
        conteo += matriz[genero][i]
    print('Cantidad de temas en el genero ' + str(asignacion_genero(genero) + '---> ' + str(conteo)))


# ----------------------------------------------PUNTO 5-----------------------------------------------------------------
def busqueda_binaria_nombre(vec, nombre):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if nombre == vec[c].nombre:
            return c
        if nombre < vec[c].nombre:
            der = c - 1
        else:
            izq = c + 1
    return - 1


# ----------------------------------------------PUNTO 6-----------------------------------------------------------------
def crear_y_cargar_archivo_binario(vec, idioma, nombre_archivo):
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].idioma == idioma:
            pickle.dump(vec[i], m)
    m.close()


# ----------------------------------------------PUNTO 7-----------------------------------------------------------------
def mostrar_archivo(nombre_archivo):
    m = open(nombre_archivo, 'rb')
    t = os.path.getsize(nombre_archivo)

    while m.tell() < t:
        a = pickle.load(m)
        print(a)
    m.close()
