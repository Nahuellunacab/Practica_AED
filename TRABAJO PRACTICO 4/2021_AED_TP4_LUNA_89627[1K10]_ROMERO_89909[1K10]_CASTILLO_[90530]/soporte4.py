import os.path
import pickle


# ------------------------------------------MENU DE OPCIONES------------------------------------------------------------
def menu_opciones():
    print('MENU DE OPCIONES\n'
          '---------------------------------\n'
          '1 - Cargar datos en archivo.\n'
          '2 - Sumar revision.\n'
          '3 - Menor votado.\n'
          '4 - Popularidad 2000\n'
          '5 - Publicaciones por decada\n'
          '6 - Guardar populares.\n'
          '7 - Mostrar archivo.\n'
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
class Libros:
    def __init__(self, titulo, revisiones, publicacion, idioma, rating, isbn):
        self.titulo = titulo
        self.revisiones = revisiones
        self.publicacion = publicacion
        self.idioma = idioma
        self.rating = rating
        self.isbn = isbn

    def __str__(self):
        res = ''
        res += 'TITULO: ' + str(self.titulo)
        res += ' -|- REVISIONES: ' + str(self.revisiones)
        res += ' -|- AÑO DE PUBLICACION: ' + str(self.publicacion)
        res += ' -|- IDIOMA: ' + str(self.idioma)
        res += ' -|- RATING: ' + str(self.rating)
        res += ' -|- ISBN: ' + str(self.isbn)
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
        m = open(archivo, 'rt', encoding='utf8')
        # Salteamos la primera linea
        m.readline()
        # interar linea por linea
        for linea in m:
            # Eliminamos las comas
            datos = linea.split(',')
            # Borramos el caracter de salto de linea en el ultimo campo
            if datos[5][-1] == '\n':
                datos[5] = datos[5][: -1]
            # creamos el registro de paises
            l = Libros(datos[0], int(datos[1]), int(datos[2]), int(datos[3]), float(datos[4]), datos[5])

            # Aplicamos la funcion add in order con busqueda binaria
            add_in_order(vec, l)
    m.close()
    print('CARGA REALIZADA CON EXITO...')


# Se agrega el nuevo libro por orden de isbn (en orden descendente)
def add_in_order(vector, registro):
    n = len(vector)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vector[c].isbn == registro.isbn:
            pos = c
            break
        if registro.isbn < vector[c].isbn:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vector[pos:pos] = [registro]


# ----------------------------------------------PUNTO 2-----------------------------------------------------------------
def sumar_revision(vec, opcion):
    if opcion == 1:
        print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tBUSQUEDA POR ISBN')
        num = input('Ingrese el codigo isbn que desea buscar el libro: ')
        while not validacion_isbn(num):
            print('ISBN no valido, por favor ingrese nuevamente.')
            num = input('Ingrese el codigo isbn que desea buscar el libro: ')
        print('°' * 140)

        t = busqueda_binaria_isbn(vec, num)
        if t >= 0:
            print('Libro encontrado...')
            vec[t].revisiones += 1
            print(vec[t])
        else:
            print('No se encontro ningun libro con ese codigo ISBN...')
    elif opcion == 2:
        print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t\tBUSQUEDA POR TITULO')
        nom = input('Ingrese el titulo del libro que desea buscar: ')
        validacion_titulo_vacio(nom)
        print('°' * 140)

        t = busqueda_secuencial_titulo(vec, nom)
        if t >= 0:
            print('Libro encontrado...')
            vec[t].revisiones += 1
            print(vec[t])
        else:
            print('No se encontro ningun libro con ese titulo...')


# Validacion de la opcion de busqueda
def validacion_opcion():
    print('A continuacion se le va a mostrar las formas de busqueda de un libro, seleccione la opcion que desee.\n\n'
          '\t\t\t\t\t\t\t1 - Busqueda por ISBN.\t\t\t\t\t\t\t\t\t2 - Busqueda por titulo.\n')
    opcion = int(input('Ingrese como quiere buscar el libro:'))
    # Validacion de opcion
    while opcion > 2 or opcion < 1:
        print('ERROR la opcion que ingreso es incorrecta, por favor ingrese una opcion valida.\n'
              '1 - Busqueda por ISBN.\t\t\t\t 2 - Busqueda por titulo.')
        opcion = int(input('Ingrese como quiere buscar el libro:'))
    return opcion


def busqueda_secuencial_titulo(vec, nombre):
    for i in range(len(vec)):
        if nombre == vec[i].titulo:
            return i
    return -1


# Busqueda secuencial por codigo isbn
def busqueda_binaria_isbn(vec, num):
    izq, der = 0, len(vec) - 1
    while izq <= der:
        c = (izq + der) // 2
        if num == vec[c].isbn:
            return c
        if num < vec[c].isbn:
            der = c - 1
        else:
            izq = c + 1
    return - 1


# Se valida que ingrese un titulo
def validacion_titulo_vacio(titulo):
    while titulo == '' or titulo == ' ':
        titulo = input('Ingrese un titulo valido por favor: ')
    return titulo


# Funcion reciclada de TP3
def validacion_isbn(codigo):
    digitos = '0123456789'
    cantidad_digitos = 0
    cantidad_x = 0
    v = []
    for i in codigo:
        if i in digitos:
            cantidad_digitos += 1
            v.append(int(i))
        elif i == 'X':
            cantidad_x += 1
            v.append(i)
    if cantidad_digitos == 10:
        if ((10 * v[0] + 9 * v[1] + 8 * v[2] + 7 * v[3] + 6 * v[4] + 5 * v[5] +
             4 * v[6] + 3 * v[7] + 2 * v[8] + v[9]) % 11) == 0:
            return True
    elif cantidad_digitos == 9 and cantidad_x == 1:
        return True
    else:
        return False


# ----------------------------------------------PUNTO 3-----------------------------------------------------------------
def mayor_revisiones(vec):
    mas_revisiones = 0
    datos_mayor = None
    total_rating = 0
    contador_idioma = 0
    promedio_rating = None
    for i in range(len(vec)):
        if vec[i].revisiones > mas_revisiones:
            mas_revisiones = vec[i].revisiones
            datos_mayor = vec[i]
        # Se guarda el promedio del libro en ese idioma.
        if vec[i].idioma == datos_mayor.idioma:
            total_rating += vec[i].rating
            contador_idioma += 1

        promedio_rating = round(total_rating // contador_idioma, 2)

    print('El libro con mayor cantidad de revisiones es: ')
    print(datos_mayor)
    print('El promedio de rating del idioma ' + str(datos_mayor.idioma) + ' es: ', promedio_rating)
    if datos_mayor.rating == promedio_rating:
        print('El rating del libro ' + str(datos_mayor.titulo) + ' es igual al del promedio de su mismo idioma.')
    elif datos_mayor.rating > promedio_rating:
        print('El rating del libro ' + str(datos_mayor.titulo) + ' es mayor al del promedio de su mismo idioma.')
    else:
        print('El rating del libro ' + str(datos_mayor.titulo) + ' es menor al del promedio de su mismo idioma.')


# ----------------------------------------------PUNTO 4-----------------------------------------------------------------
def generar_matriz(vec):
    print('Por favor aguarde un momento, se esta realizando la carga...')
    # Se genera la matriz con 27 filas y 21 columnas
    mat = [[None] * 21 for _ in range(27)]  # 27x21
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            mat[i][j] = mayor_rating(vec, j + 2000, i + 1)
            # Se muestra la matriz a medida que se realiza la carga
            if mat[i][j] is not None:
                # Solo se muestran las celdas de la matriz que no estan vacias.
                print('idioma: ' + str(i + 1), 'Año: ' + str(j + 2000), '---->', mat[i][j])
                print('_' * 300)
    return mat


# Funcion que devuelve el libro con mayor rating de un año e idioma en especifico.
def mayor_rating(vec, ano, idioma):
    mayor = -1
    datos_mayor = None
    for i in range(len(vec)):
        if vec[i].rating > mayor:
            if vec[i].publicacion == ano:
                if vec[i].idioma == idioma:
                    mayor = vec[i].rating
                    datos_mayor = vec[i]

    return datos_mayor


# ----------------------------------------------PUNTO 5-----------------------------------------------------------------
def libro_por_decada(vec):
    # Creamos el vector de conteo
    conteo = [0] * 10
    for i in range(len(vec)):
        if 1900 <= vec[i].publicacion < 2000:
            ano = (vec[i].publicacion - 1900) // 10
            conteo[ano] += 1
    # Mostramos los datos del vector de conteo
    mayor = - 1
    decada_mayor = []
    for i in range(len(conteo)):
        decada = (i * 10) + 1900
        # Verificamos que se impriman los valores distintos de cero.
        if conteo[i] != 0:
            print('Decada: ' + str(decada) + ' --> Cantidad de libros: ' + str(conteo[i]))
        # Decada con mas publicaciones.
        if conteo[i] > mayor:
            decada_mayor = [decada]
        elif conteo[i] == mayor:
            decada_mayor.append(decada)
    print('-' * 140)
    if len(decada_mayor) == 1:
        print('La decada con mayor cantidad de libros publicados es:', decada_mayor[0])
    else:
        print('Las decadas con mayor cantidad de libros publicados son: ')
        for i in range(len(decada_mayor)):
            print('Decada ', decada_mayor[i])


# ----------------------------------------------PUNTO 6-----------------------------------------------------------------
def cargar_archivo(matriz, nombre_archivo):
    total = 0
    m = open(nombre_archivo, 'wb')
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] is not None:
                pickle.dump(matriz[i][j], m)
                total += 1
    m.close()
    print('Carga realizada con exito...')
    print('Se cargaron un total de ' + str(total) + ' registros.')


# ----------------------------------------------PUNTO 7-----------------------------------------------------------------
def mostrar_archivo(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        print('El archivo no existe...')
    else:
        m = open(nombre_archivo, 'rb')
        # Almacenamos en t el tamaño del archivo
        t = os.path.getsize(nombre_archivo)
        while m.tell() < t:
            libro = pickle.load(m)
            print(libro)
            print('_' * 300)
        m.close()
