import registro
import validaciones
import pickle
import os.path


def mostrar_vector(vec, titulo=None):
    """
    Muestra todos los elementos de un vector
    :param vec: El vector con los elementos a mostrar
    :param titulo: El título a mostrar. None por defecto
    :return: None
    """
    # Se imprime el título (si se envió uno)
    if titulo is not None:
        print(titulo)

    # Se imprimen los registros
    for reg in vec:
        print(reg)


def mostrar_menu():
    """
    Muestra el menú de opciones y aguarda la selección del usuario
    :return: Opción seleccionada por el usuario
    """
    print('-' * 80)
    print('Menú de opciones')
    print('1. Cargar vector')
    print('2. Mostrar vector')
    print('3. Generar archivo')
    print('4. Buscar película')
    print('5. Cantidad por género/calificación')
    print('0. Salir')
    print('-' * 80)

    opcion = int(input('Ingrese su opción: '))

    return opcion


def add_in_order(v, p):
    """
    Agrega la película p en el vector v, pero
    en la posición que corresponde para que el
    vector quede ordenado por código de película.
    :param v: El vector donde queremos agregar la película
    :param p: La película a agregar ordenada
    :return: None
    """
    n = len(v)
    pos = n

    izq, der = 0, n - 1
    while izq <= der:

        c = (izq + der) // 2

        if p.codigo == v[c].codigo:
            pos = c
            break

        if p.codigo < v[c].codigo:
            der = c - 1
        else:
            izq = c + 1

    if izq > der:
        pos = izq

    # Aquí ya sabemos DONDE debería ir el nuevo
    # elemento. Ahora hay que agregarlo
    v[pos:pos] = [p]


def cargar_vector(n):
    """
    Generar un vector con n películas con datos aleatorios
    :param n: La cantidad de películas
    :return: un vector con n películas
    """
    v = []
    for i in range(n):
        # Genero una película con valores aleatorios
        pelicula = registro.read_aleatorio()
        # Agrego en v, en ORDEN, esa película
        add_in_order(v, pelicula)

    return v


def generar_archivo(v, genero, fd):
    """
    Genera un archivo binario (llamado fd) con todas las películas
    que están en v y que son del género genero
    :param v: El vector con todas las películas
    :param genero: el género a filtrar
    :param fd: El nombre del archivo
    :return: None
    """
    # Abrir el archivo
    m = open(fd, 'wb')

    # Grabar los registros
    for pelicula in v:
        if pelicula.genero == genero:
            pickle.dump(pelicula, m)

    # Cerrar el archivo
    m.close()


def leer_archivo(nombre):
    """
    Muestra todos los registros que hay en el archivo
    nombre
    :param nombre: El nombre del archivo a abrir
    :return: None
    """

    if os.path.exists(nombre):
        # Abrir el archivo
        m = open(nombre, 'rb')
        # Tamaño
        tam = os.path.getsize(nombre)
        # recorrerlo
        while m.tell() < tam:
            p = pickle.load(m)
            print(p)

        # Cerrar
        m.close()
    else:
        print('El archivo', nombre, 'no existe!.')


def buscar_binaria(v, cod):
    """
    Realiza una búsqueda binaria en v para ubicar
    una película cuyo código es cod
    :param v: El vector con todas las películas
    :param cod: El código a buscar
    :return: El índice donde se encontró la película o -1
    si no se encontró
    """
    izq, der = 0, len(v) - 1

    while izq <= der:
        c = (izq + der) // 2
        if cod == v[c].codigo:
            return c

        if cod < v[c].codigo:
            der = c - 1
        else:
            izq = c + 1

    return -1


def generar_matriz(v):
    """
    Genera una matriz de conteo donde
    las filas representan el genero y las
    columnas representan la calificación
    :param v: El vector con todas las películas
    :return: Una matriz donde cada celda es la cuenta
    de cantidad de películas para ese género y esa
    calificación.

    La matríz tendrá 6 filas y 5 columnas
    """
    mat = [[0] * 5 for i in range(6)]

    """
    0 0 0 0 0
    0 0 0 0 0
    0 0 0 0 0
    0 0 0 0 0
    0 0 0 0 0
    0 0 0 0 0
    """

    for pelicula in v:
        fila = pelicula.genero
        col = pelicula.calificacion - 1
        mat[fila][col] += 1

    return mat


def mostrar_matriz(mat):
    filas = len(mat)

    for i in range(filas):
        for j in range(len(mat[i])):
            if mat[i][j] != 0:
                print('Genero:', registro.convertir_cod_genero(i),
                      'Calificación: ', j + 1, 'estrellas',
                      ' --> Cant.:', mat[i][j])


def principal():
    op = -1

    v_peliculas = None

    while op != 0:
        # Menú
        op = mostrar_menu()

        if op == 1:
            n = validaciones.validar_positivo('Cantidad de Películas: ')
            v_peliculas = cargar_vector(n)

        elif op >= 2 and op <= 5:
            # Control de la carga
            if v_peliculas is not None:

                if op == 2:
                    mostrar_vector(v_peliculas, 'Películas')

                elif op == 3:
                    genero = validaciones.validar_rango(0, 5, 'Ingrese género: ')
                    nombre = 'Series_' + str(genero) + '.dat'
                    # nombre = 'Series_{}.dat'.format(genero)
                    generar_archivo(v_peliculas, genero, nombre)
                    # Mostrarlo
                    leer_archivo(nombre)

                elif op == 4:
                    codigo = validaciones \
                        .validar_positivo('Ingrese código a buscar: ')

                    indice = buscar_binaria(v_peliculas, codigo)
                    if indice != -1:
                        print('Encontrada!')
                        pel = v_peliculas[indice]
                        print(pel)
                        nueva_cal = validaciones \
                            .validar_rango(1, 5, 'Ingrese nueva calificación: ')
                        # Reemplazo la calificación
                        pel.calificacion = nueva_cal
                    else:
                        print('La película no se encuentra')

                elif op == 5:
                    mat = generar_matriz(v_peliculas)
                    mostrar_matriz(mat)
            else:
                print('Debe cargar las películas primero')

        # Salir
        elif op == 0:
            print('Hasta luego')

        else:
            print('Opción inválida')


if __name__ == '__main__':
    principal()
