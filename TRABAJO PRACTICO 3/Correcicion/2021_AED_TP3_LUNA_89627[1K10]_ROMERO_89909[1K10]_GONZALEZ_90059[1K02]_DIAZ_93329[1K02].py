__author__ = 'GRUPO TP3_G005'

from Soporte_TP3 import *


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t|---GESTION DE LIBROS EN UNA BIBLIOTECA---|')
    print('-' * 139)

    eleccion = 0
    # Creamos el arreglo vacio, donde van a estar almacenados los libros..
    libros = []
    while eleccion != 8:
        print('\nMENU DE OPCIONES:\n'
              '1 - Generacion de carga de libros.\n'
              '2 - Mostrar libros.\n'
              '3 - Ver el genero mas popular, y cuantos hay por genero.\n'
              '4 - Libro mas caro de un idioma en particular.\n'
              '5 - Busqueda de libro por ISBN.\n'
              '6 - Libros de genero mas popular.\n'
              '7 - Consulta de precio por grupo.\n'
              '8 - Salir\n')
        eleccion = int(input('Ingrese la opcion que desee elegir:'))

        print('~' * 140)
        if eleccion == 8:
            break

        # se hace el codigo para la opcion 1.
        elif eleccion == 1:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t---CARGA DE LIBROS---')

            print('Las cargas que se realizen se suman a los libros previamente cargados.\n')

            # Le decimos al usuario que cargue el numero de libros que deseea cargar en la base de datos.
            n = int(input('Ingrese la cantidad de libros que deseea cargar: '))
            # Validamos que el numero ingresado sea mayor o igual a 1
            while n < 1:
                print('ERROR, debe ser mayor o igual a 1')
                n = int(input('Ingrese la cantidad de libros que deseea cargar: '))

            # Se le pregunta al usuario si quiere una carga manual o automatica
            print('\nPor favor seleccione la carga que desee:')
            print('1) Carga manual.\n'
                  '2) Carga automatica.\n')
            opcion = int(input('Elija su opcion: '))
            print()

            # Validacion de la opcion que elije el usuario
            while opcion != 1 and opcion != 2:
                print('Error al seleccionar la opcion, ingrese nuevamente su opcion a elegir: ')
                print('Por favor seleccione la carga que desee:')
                print('1) Carga manual.\n'
                      '2) Carga automatica.\n')
                opcion = int(input('Elija su opcion: '))
                print()

            # Carga manual
            if opcion == 1:
                libros = carga_Manual(libros, n)

            # Carga automatica
            elif opcion == 2:
                libros = carga_Automatica(libros, n)
            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        # Se hace el codigo para la opcion 2.
        elif eleccion == 2:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t---LIBROS EN STOCK---\n')
            if len(libros) != 0:
                print('A continuacion se muestran los libros ordenados alfabeticamente:\n')
                ordenamientoSeleccionDirecta(libros)
                print('¨' * 139)
                muestra_stock(libros)

            else:
                print('Todavia no hay libros cargados.\n')
            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        # Se hace el codigo para la opcion 3.
        elif eleccion == 3:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t---CANTIDAD DE LIBROS POR GENERO---\n')
            if len(libros) != 0:
                print(
                    'A continuacion se muestra la cantidad de libros que hay por genero, y cual es el '
                    'genero mas popular.\n')
                muestraGeneros(libros)
            else:
                print('Todavia no hay libros cargados.\n')
            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        # Se hace el codigo para la opcion 4.
        elif eleccion == 4:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t---LIBRO DE MAYOR PRECIO EN UN IDIOMA---\n')
            if len(libros) != 0:
                idioma_elegido = eleccion_Idioma() - 1
                l_selec = librosConIdioma(libros, idioma_elegido)
                if len(l_selec) == 1:
                    print('El libro con mayor precio del idioma', seleccionIdioma(idioma_elegido), 'es ',
                          l_selec[0].titulo,
                          'con un precio de ', l_selec[0].precio, '$')
                elif len(l_selec) > 1:
                    ordenamientoPorPrecio2(l_selec)
                    print('El libro con mayor precio del idioma', seleccionIdioma(idioma_elegido), 'es ',
                          l_selec[0].titulo,
                          'con un precio de ', l_selec[0].precio, '$')
                else:
                    print('No hay ningun libro en stock con ese genero.')
            else:
                print('Todavia no hay libros cargados en stock.')

            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        # Se hace el codigo para la opcion 5.
        elif eleccion == 5:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t---BUSQUEDA DE ISBN EN STOCK---\n')
            if len(libros) != 0:
                isbn_elegido = input('Ingrese el isbn que desea buscar en el stock: ')

                # Validamos el isbn ingresado por el usuario.
                while not validacionISBN(isbn_elegido):
                    print('El isbn ingresado no es valido, ingrese un isbn valido para poder realizar la busqueda.')
                    isbn_elegido = input('Ingrese el isbn que desea buscar en el stock: ')

                # Se aplica busqueda secuencial para ver si el libro se encuentra cargado.
                # CORRECCION: Está buscando dos veces, recorriendo el arreglo dos veces. Debería usar una variable
                # CORRECCION: auxiliar.
                if busquedaSecuencialISBN(libros, isbn_elegido) >= 0:
                    posicion = busquedaSecuencialISBN(libros, isbn_elegido)
                    print('---> Tenga en cuenta que el libro que se encuentre se le va a sumar un 10 %')
                    print()
                    print('¨' * 139)
                    print('Titulo:', libros[posicion].titulo, '\tISBN:', libros[posicion].codigo, '\tGenero:',
                          seleccionDeGenero(libros[posicion].genero), '\tIdioma:',
                          seleccionIdioma(libros[posicion].idioma), '\tPrecio:',
                          round(libros[posicion].precio + calculo10PorCiento(libros[posicion].precio), 2), "$")
                    # CORRECCION: Calcula el 10% pero no modifica el libro en el arreglo.
                    print('¨' * 139)

                else:
                    print('El codigo isbn ingresado no pertenece a ningun libro del stock.')

            else:
                print('No hay libros cargados en stock.')
            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        # Se hace el codigo para la opcion 6
        elif eleccion == 6:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t  ---LIBROS DEL GENERO MAS POPULAR---\n')
            if len(libros) != 0:
                # CORRECCION: Deberían tener el valor guardado del punto 3, no calcular todo de nuevo.
                libros_por_genero = cantidadLibrosPorGenero(libros)
                posicion_genero = busquedaPosicion(libros_por_genero, max(libros_por_genero))
                print('El genero mas popular es: ', seleccionDeGenero(posicion_genero))
                print('\nA continuacion se muestran los libros del genero ordenados por precio de mayor a menor: ')

                # Guardamos los libros del genero mas popular en este vector:
                libros_G_popular = librosGeneroPopular(libros, posicion_genero)
                # Se ordenan los libros por precio.
                libros_G_popular = ordenamientoPorPrecio(libros_G_popular)
                # se muestran los libros
                print('¨' * 100)
                for i in range(len(libros_G_popular)):
                    print('Titulo:', libros_G_popular[i].titulo, '\tISBN:', libros_G_popular[i].codigo, '\tGenero:',
                          seleccionDeGenero(libros_G_popular[i].genero), '\tIdioma:',
                          seleccionIdioma(libros_G_popular[i].idioma), '\tPrecio:',
                          libros_G_popular[i].precio, "$")
                    print('¨' * 100)
            else:
                print('Todavia no hay libros cargados.')
            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        # Se hace el codigo para la opcion 7
        elif eleccion == 7:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t   ---CONSULTA DE PRECIO POR GRUPOS---\n')
            if len(libros) != 0:
                cantidad_carga = int(input('Ingrese la cantidad de codigos quiere consultar:'))
                consulta = []
                precio_total = 0
                for i in range(cantidad_carga):
                    isbn = input('ingrese el codigo isbn a consultar: ')
                    while busquedaISBN(consulta, isbn) >= 0:
                        print('Ese codigo ya fue ingresado como consulta, por favor ingrese un codigo nuevo.')
                        isbn = input('ingrese el codigo isbn a consultar: ')
                    # se valida el codigo isbn
                    while not validacionISBN(isbn):
                        print('ERROR, codigo no valido.')
                        isbn = input('ingrese el codigo isbn a consultar: ')
                    print()
                    consulta.append(isbn)
                for i in range(len(consulta)):
                    t = busquedaSecuencialISBN(libros, consulta[i])
                    if t >= 0:
                        print('Se encontró el libro: ', libros[t].codigo, '\ttitulo: ', libros[t].titulo, '\tPrecio: ',
                              libros[t].precio, "$")
                        precio_total += libros[t].precio
                    else:
                        print('No se encontro ningun libro con el codigo: ', consulta[i])

                if precio_total > 0:
                    print('\nEl precio total a pagar es: ', precio_total, "$")
            else:
                print('Todavia no hay libros cargados.')
            print('-' * 140)
            print('\t\t\t\t\t\t\t\t\t\t\t  |---------------------------------------|')
            print('-' * 140)

        else:
            print('la opcion ingresada no es correcta, porfavor ingrese nuevamente')


if __name__ == '__main__':
    principal()
    print('Autores:', __author__)
