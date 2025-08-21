from soporteR import *


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t|---SISTEMA DE GESTION DE LISTAS MUSICALES---|')
    eleccion = 0
    vec = []
    nombre_archivo = 'musica.csv'
    bandera1 = True
    bandera3 = False
    mat = None
    while eleccion != 8:
        eleccion = validacion_eleccion()
        if eleccion == 8:
            print('FIN DEL PROGRAMA')
            break
        elif eleccion == 1:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---CARGA DE DATOS DEL ARCHIVO---')

            # Validacion para que el vector no se cargue dos veces
            if bandera1:
                registro_archivo(nombre_archivo, vec)
                bandera1 = False
            mostrar_tema(vec)

        elif len(vec) != 0:
            if eleccion == 2:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---CARGA DE DATOS DE IDIOMA ESPECIFICO---')
                print('En este punto usted debera ingresar un numero n que simboliza la cantidad de temas'
                      ' que se van a cargar en un vector y un numero i,\n que simboliza el idioma de los temas que'
                      ' se van a cargar en el vector de registros.\n')
                vec2 = []
                n = validacion_n()
                i = validacion_i()
                carga_datos_vector(vec, n, i, vec2)
                print('Temas que se cargaron:')
                mostrar_tema(vec2)
                cantidad_datos_cargados(vec2, n)

            elif eleccion == 3:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---MATRIZ CON GENERO E IDIOMA---')
                print('En este punto se genera una matriz de conteo en donde las filas son los generos y'
                      ' el idioma son las columnas, solo se imprimen\n los valores distinto de cero.')
                mat = generar_matriz(vec)
                mostrar_matriz(mat)
                bandera3 = True

            elif eleccion == 4:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---CANTIDAD DE TEMAS POR GENERO ESPECIFICO---')
                print('A partir de la matriz generada en el punto 4 se muestra la cantidad de temas por el genero'
                      ' que usted ingrese a continuacion.\n')
                if bandera3:
                    g = validacion_g()
                    cantidad_genero_matriz(mat, g)
                else:
                    print('La matriz del punto 3 todavia no fue generada.')

            elif eleccion == 5:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---BUSQUEDA POR TITULO---')
                print('A continuacion usted debe ingresar un titulo de cancion que desee buscar en el vector de'
                      ' registros.')
                x = input('ingrese el titulo que desee buscar en el vector: ')
                t = busqueda_binaria_nombre(vec, x)
                if t >= 0:
                    print('Tema encontrado...')
                    print(vec[t])
                else:
                    print('Tema no encontrado...')

            elif eleccion == 6:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---GENERAR ARCHIVO CON TEMAS DE IDIOMA ESPECIFICO---')
                print('A continuacion usted debe ingresar un idioma que se va a utilizar para filtrar los temas'
                      ' que se van a cargar en el archivo binario.\n')
                i = validacion_i()
                nombre_archivo = 'Musicaldioma' + str(i) + '.dat'
                crear_y_cargar_archivo_binario(vec, i, nombre_archivo)
                print('Carga de archivo binario realizada con exito')

            elif eleccion == 7:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---VERIFICAR EXISTENCIA DE ARCHIVO---')
                print('A continuacion se verifica si existe un archivo de determinado idioma que usted ingresa a'
                      ' continuacion, si existe se muestra, y si\n no existe se genera.\n')
                i = validacion_i()
                nombre_archivo2 = 'Musicaldioma' + str(i) + '.dat'
                if not os.path.exists(nombre_archivo2):
                    print('El archivo ' + str(nombre_archivo2) + ' no existe, a continuacion se genera.\n')
                    crear_y_cargar_archivo_binario(vec, i, nombre_archivo2)
                    mostrar_archivo(nombre_archivo2)
                else:
                    print('El archivo ' + str(nombre_archivo2) + ' existe, a continuacion se muestra su contenido.\n')
                    mostrar_archivo(nombre_archivo2)
        else:
            print('El vector del punto 1 todavia no fue generado.')


if __name__ == '__main__':
    principal()
