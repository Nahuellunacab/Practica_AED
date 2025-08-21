__author__ = 'GRUPO TP3_G005'
import random


# Constructor de arreglo
class Libro:
    def __init__(self, isbn, titulo, genero, idioma, precio):
        self.codigo = isbn
        self.titulo = titulo
        self.genero = genero
        self.idioma = idioma
        self.precio = precio


#
#
#
#
# Funciones generales
def validacionISBN(codigo):
    digitos = '0123456789'
    cantidad_digitos = 0
    cantidad_guiones = 0
    v = []
    for i in codigo:
        if i in digitos:
            cantidad_digitos += 1
            v.append(int(i))
        if i == '-':
            cantidad_guiones += 1
    if cantidad_digitos == 10 and cantidad_guiones == 3:
        if ((10 * v[0] + 9 * v[1] + 8 * v[2] + 7 * v[3] + 6 * v[4] + 5 * v[5] +
             4 * v[6] + 3 * v[7] + 2 * v[8] + v[9]) % 11) == 0:
            return True
    else:
        return False


def validacionDistintoCero(number):
    if number <= 0:
        return True
    else:
        return False


def seleccionIdioma(numero):  # Vector
    idiomas = ['Español', 'Ingles', 'Frances', 'Italiano', 'Otros']
    return idiomas[numero]


def idiomaAzar():  # Vector
    # CORRECCION: Idealmente el arreglo debería estar declarado una sola vez fuera de la función
    idiomas = ['Español', 'Ingles', 'Frances', 'Italiano', 'Otros']
    return random.randint(0, len(idiomas) - 1)


def seleccionDeGenero(numero):  # Vector
    generos = ['Autoayuda', 'Arte', 'Ficcion', 'Computacion', 'Economia', 'Escolar', 'Drama',
               'Gastronomia', 'Infantil', 'Otros']
    return generos[numero]


def generoAzar():  # Vector
    generos = ['Autoayuda', 'Arte', 'Ficcion', 'Computacion', 'Economia', 'Escolar', 'Drama',
               'Gastronomia', 'Infantil', 'Otros']
    return random.randint(0, len(generos) - 1)


def cantidadLibrosPorGenero(libros):
    libros_por_genero = [0] * 10
    for i in range(len(libros)):
        j = libros[i].genero
        libros_por_genero[j] += 1
    return libros_por_genero


# Se ordenan los libros por precio
def ordenamientoPorPrecio(v):
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].precio < v[j].precio:
                v[i], v[j] = v[j], v[i]
    return v


def librosGeneroPopular(vector, genero):
    librosss = []
    for i in range(len(vector)):
        if vector[i].genero == genero:
            librosss.append(vector[i])
    return librosss


def calculo10PorCiento(number):
    return (10 * number) / 100


def busquedaSecuencialISBN(v, codigo):  # Busqueda en registro
    for i in range(len(v)):
        if codigo == v[i].codigo:
            return i
    return - 1


def busquedaPosicion(vector, numero):
    for i in range(len(vector)):
        if numero == vector[i]:
            return i
    return -1


# Funcion en la que se busca el titulo del libro en el vector que contiene todos los libros cargados
def busquedaSecuencial(v, titulo):  # Busqueda en registro
    for i in range(len(v)):
        if titulo in v[i].titulo:
            return True
    return False


# Se ordenan los titulos en orden alfabetico
def ordenamientoSeleccionDirecta(v):
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].titulo > v[j].titulo:
                v[i], v[j] = v[j], v[i]
    return v


#
#
#
#
#

# Funciones punto 1
def muestraArreglo(libro):
    print('ISBN: ', libro.codigo, '\tTitulo: ', libro.titulo, '\t\tGenero: ',
          seleccionDeGenero(libro.genero), '\t\tIdioma: ', seleccionIdioma(libro.idioma),
          '\t\tPrecio: ', libro.precio, "$")


def creacionISBN():
    code_parcial = ''
    bandera = False
    # el ciclo llega a su fin cuando la validacion del codigo es verdadero.
    while not bandera:
        # Inicializamos las variables que vamos a utilizar
        code = ''
        code_parcial = ''
        num_aleatorio = random.randint(1, 4)
        contador_digitos = 0

        for i in range(10):
            code = code + str(random.randint(0, 9))
        for i in code:
            contador_digitos += 1
            code_parcial += str(i)
            # segun el numero aleatorio generado al principio definimos los distintos tipos de ISBN
            if num_aleatorio == 1:
                if contador_digitos == 2 or contador_digitos == 6 or contador_digitos == 9:
                    code_parcial += str('-')
            elif num_aleatorio == 2:
                if contador_digitos == 1 or contador_digitos == 5 or contador_digitos == 9:
                    code_parcial += str('-')
            elif num_aleatorio == 3:
                if contador_digitos == 3 or contador_digitos == 6 or contador_digitos == 9:
                    code_parcial += str('-')
            elif num_aleatorio == 4:
                if contador_digitos == 3 or contador_digitos == 7 or contador_digitos == 9:
                    code_parcial += str('-')
        # CORRECCION: Técnicamente el último dígito es un dígito verificador, así que podrían haberlo generado
        # CORRECCION: directamente con el valor que les falta para llegar al módulo 11.
        if validacionISBN(code_parcial):
            bandera = True
    return code_parcial


def tituloAzar():
    titles = ['La Biblia', 'Harry Potter', 'Señor de los anillos', 'El principito', 'Alicia',
              'El codigo Da Vinci', 'El regreso de Sherlock', 'Calculo 1', 'Romeo y Julieta',
              'Dracula', 'Cien años de soledad', 'Los puentes de Madison', 'Heidi', 'El guardian entre el centeno',
              'El alquimista', 'Las aventuras de Pinocho', 'Diez negritos', 'El hobbit', 'Don Quijote de la Mancha',
              'Orgullo y prejuicio', 'El diario de Ana Frank', 'Mujercitas', 'Apunte AED', 'Analisis matematico 1']
    return titles[random.randint(0, len(titles) - 1)]


# CORRECCION: Por pep-8 los métodos deberían tener sólo minúsculas.
def carga_Automatica(libros, n):
    print('Libros Cargados con exito')
    for i in range(n):
        # validamos que el titulo que se carga no exista en el vector:
        titulo = tituloAzar()
        while busquedaSecuencial(libros, titulo):
            titulo = tituloAzar()

        genero_parcial = generoAzar()
        idioma_parcial = idiomaAzar()

        # Cargamos los datos al registro
        libro_parcial = Libro(creacionISBN(),
                              titulo,
                              genero_parcial,
                              idioma_parcial,
                              round(random.uniform(1, 10000), 2))
        libros.append(libro_parcial)
    return libros


# CORRECCION: Se podría generalizar un poco esta función
def validacionIdioma(number):
    if 0 >= number or number > 5:
        return True
    else:
        return False


def carga_Idioma():
    print('\n1- Español\t2-Ingles\t3-Frances\t4-Italiano\t5-Otros')
    idioma = int(input('Ingrese el numero correspondiente al idioma que desee cargar: '))
    while validacionIdioma(idioma):
        print('ERROR, numero fuera del rango.')
        idioma = int(
            input('\nIngrese nuevamente el numero correspondiente al idioma que desee cargar: '))
    return idioma


def validacionTituloVacio(title):
    # CORRECCION: la última condición no hace lo que piensan.
    if title == '' or title == ' ' or title == int:
        return True
    else:
        return False


def carga_titulo(libros):
    titulo = input('\nCargue el titulo del libro: ')
    while busquedaSecuencial(libros, titulo):
        print('ERROR, ese libro ya esta cargado en la base de datos.')
        titulo = input('\nCargue el titulo del libro nuevamente: ')
    while validacionTituloVacio(titulo):
        print('ERROR, el titulo ingresado es incorrecto.')
        titulo = input('\nCargue el titulo del libro: ')
    return titulo


def validacionNGenero(number):  # Vector
    if 0 > number or number > 9:
        return True
    else:
        return False


def validcacion_Genero():
    print('\n0- Autoayuda\t1-Arte\t2-Ficcion\t3-Computacion\t4-Economia\t5-Escolar\t6-Drama\t'
          '7-Gastronomia\t8-Infantil\t9-Otros')
    genero = int(input('Ingrese el numero correspondiente al genero que desee cargar: '))
    while validacionNGenero(genero):
        print('ERROR, numero fuera del rango.')
        genero = int(
            input('\nIngrese nuevamente el numero correspondiente al genero que desee cargar : '))
    return genero


def carga_Manual(libros, n):
    print('CARGA MANUAL DE LIBROS: \n')
    contador = 0
    for i in range(n):
        contador += 1
        if contador > 1:
            print('-' * 50)
            print('Cargue los datos del siguiente libro:')

        # Se le pide al usuario que comienze a cargar los datos del libro
        # Se valida el codigo ISBN ingresado por el usuario.
        codigo = input('\nCargue el codigo isbn del libro:')
        while not validacionISBN(codigo):
            codigo = input('Error, ingrese un codigo isbn valido:')
        # se valida que el codigo ingresado no este cargado ya:
        while busquedaSecuencialISBN(libros, codigo) >= 0:
            print('El codigo ingresado ya pertenece a un libro del stock, ingrese uno nuevamente.')
            # CORRECCION: Si acá ingreso un ISBN inválido lo va a tomar bien, el while de validación debería ser una
            # CORRECCION: función que se llame.
            codigo = input('\nCargue el codigo isbn del libro:')

        # Se valida que el titulo ingresado no este cargado ya en el vector:
        titulo = carga_titulo(libros)

        genero = validcacion_Genero()

        # Se valida que el idioma ingresado manualmente sea valido:
        print('\n1- Español\t2-Ingles\t3-Frances\t4-Italiano\t5-Otros')
        idioma = int(input('Ingrese el numero correspondiente al idioma que desee cargar: '))
        while validacionIdioma(idioma):
            print('ERROR, numero fuera del rango.')
            print('\n1- Español\t2-Ingles\t3-Frances\t4-Italiano\t5-Otros')
            idioma = int(
                input('\nIngrese nuevamente el numero correspondiente al idioma que desee cargar: '))

        # Se valida que el precio sea distinto de cero:
        precio = float(input('\nCargue el precio del libro: '))
        # CORRECCION: Debería validar que sea mayor a cero
        while validacionDistintoCero(precio):
            print('ERROR, el numero debe ser positivo mayor a 0')
            precio = float(input('\nCargue nuevamente el precio del libro: '))

        libro_parcial = Libro(codigo,
                              titulo,
                              genero,
                              idioma - 1,
                              precio)
        # Agregamos el registro al vector que contiene todos los libros:
        libros.append(libro_parcial)

    return libros


#
#
#
#
#


# funciones punto 2.
def muestra_stock(libros):
    for i in range(len(libros)):
        # CORRECCION: Podrían haber hecho la función to_string
        print('| ISBN:', libros[i].codigo, '|\t|', 'Titulo:', libros[i].titulo, '|\t|',
              'Genero:', seleccionDeGenero(libros[i].genero), '|\t|', 'Idioma:',
              seleccionIdioma(libros[i].idioma), '|\t|',
              'Precio:', libros[i].precio, '$ |')
        print('¨' * 139)


#
#
#
#
#


# funciones punto 3.
def muestraGeneros(libros):
    libros_por_genero = cantidadLibrosPorGenero(libros)
    # CORRECCION: Tienen una tupla con los géneros, deberían recorrer esa tupla y mostrar cada género y cada total, no así
    print('Autoayuda: \t\t\t\t', libros_por_genero[0],
          '\nArte: \t\t\t\t\t', libros_por_genero[1],
          '\nFiccion: \t\t\t\t', libros_por_genero[2],
          '\nComputacion: \t\t\t', libros_por_genero[3],
          '\nEconomia: \t\t\t\t', libros_por_genero[4],
          '\nEscolar: \t\t\t\t', libros_por_genero[5],
          '\nDrama: \t\t\t\t\t', libros_por_genero[6],
          '\nGastronomia: \t\t\t', libros_por_genero[7],
          '\nInfantil: \t\t\t\t', libros_por_genero[8],
          '\nOtros: \t\t\t\t\t', libros_por_genero[9])
    # Se busca en el vector de generos cual es el que ofrece mas libros
    # CORRECCION: Al final terminan recorriendo dos veces, por el max y por el otro.
    # CORRECCION: En vez de usar max deberían hacer la búsqueda de mayor normal
    genero_mayor = max(libros_por_genero)
    posicion_genero = busquedaPosicion(libros_por_genero, genero_mayor)
    print('\nEl genero que ofrece mas libros es: ', seleccionDeGenero(posicion_genero))


#
#
#
#
#

# Funciones punto 4
def eleccion_Idioma():
    print('1- Español\t2-Ingles\t3-Frances\t4-Italiano\t5-Otros\n')
    selec_idioma = int(input('Ingrese el numero de idioma que desee ingresar: '))
    print()
    while validacionIdioma(selec_idioma):
        print('ERROR, el numero ingresado no pertenece a ningun idioma.')
        print('1- Español\t2-Ingles\t3-Frances\t4-Italiano\t5-Otros\n')
        selec_idioma = int(input('\nIngrese nuevamente el numero de idioma que desee ingresar: '))
    return selec_idioma


def librosConIdioma(libros, idioma):
    n = len(libros)
    vx = []
    contador = 0
    for i in range(n):
        if idioma == libros[i].idioma:
            contador += 1
            vx.append(libros[i])
    return vx


def ordenamientoPorPrecio2(v):
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].precio < v[j].precio:
                v[i], v[j] = v[j], v[i]
    return v


#
#
#
#
#


def busquedaISBN(v, codigo):  # Busqueda en registro
    for i in range(len(v)):
        if codigo == v[i]:
            return i
    return - 1
