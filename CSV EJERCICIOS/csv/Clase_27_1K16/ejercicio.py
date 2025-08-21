import registro_canciones
import validaciones
import almacenamiento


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
    print('1. Importar lista')
    print('2. Mostrar lista')
    print('3. Buscar canción')
    print('4. Filtrar por rango')
    print('0. Salir')
    print('-' * 80)

    opcion = int(input('Ingrese su opción: '))

    return opcion


def buscar_por_nombre(v, nombre):

    # HAsta ahora no lo encontré
    indice = -1

    for i in range(len(v)):
        if v[i].nombre == nombre:
            indice = i
            break

    return indice


def filtrar_rango(v, desde, hasta):
    """
    Filtrar aquellas canciones cuyo ranking (puesto)
    esté entre desde y hasta
    :param v: Todas las canciones
    :param desde: Ranking desde el cual se desean los resultados
    :param hasta: Ranking hasta el cual se desean los resultados
    :return: Un Arreglo / Vector con aquellas canciones que cumplen el criterio
    """
    v_res = []

    for cancion in v:
        if cancion.puesto >= desde and cancion.puesto <= hasta:
            v_res.append(cancion)

    return v_res


def principal():

    v_ranking = None
    op = -1

    while op != 0:
        # Menú
        op = mostrar_menu()

        # Importar Archivo
        if op == 1:
            fd = input('Ingrese archivo a cargar: ')
            v_ranking = almacenamiento.cargar_datos(fd)
            print('Se importaron: ', len(v_ranking), 'canciones')
        # Salir
        elif op == 0:
            print('Hasta luego')

        elif 2 <= op <= 4:
            if v_ranking is not None:
                # Mostrar listado
                if op == 2:
                    mostrar_vector(v_ranking, 'Canciones')

                # Buscar Canción
                elif op == 3:
                    # Seleccionar la búsqueda
                    a_buscar = input('Ingrese tema a buscar: ')
                    # Búsqueda
                    indice = buscar_por_nombre(v_ranking, a_buscar)
                    if indice != -1:
                        cancion = v_ranking[indice]
                        print('La canción se encuentra en el puesto: ',
                              cancion.puesto)
                    else:
                        print('La canción no se encuentra!')

                # Filtrar y grabar
                elif op == 4:
                    # Pedirle puesto desde/hasta al usuario
                    puesto_desde = validaciones.validar_positivo('Ingrese puesto desde: ')
                    puesto_hasta = validaciones.validar_rango(puesto_desde, len(v_ranking) + 1)
                    # Filtrar
                    v_filtrado = filtrar_rango(v_ranking, puesto_desde, puesto_hasta)
                    mostrar_vector(v_filtrado, 'Canciones en el rango')

                    archivo_resultado = input('Ingrese nombre archivo: ')
                    almacenamiento.guardar_datos(archivo_resultado, v_filtrado)
            else:
                print('Debe importar primero el ranking')

        else:
            print('Opción inválida')


if __name__ == '__main__':
    principal()
