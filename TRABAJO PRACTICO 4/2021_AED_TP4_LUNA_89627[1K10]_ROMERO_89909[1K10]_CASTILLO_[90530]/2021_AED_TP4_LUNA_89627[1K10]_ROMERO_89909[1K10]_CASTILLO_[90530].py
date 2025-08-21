from soporte4 import *


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t|---GESTION DE LIBROS DE BIBLIOTECA---|')
    eleccion = 0
    vec = []
    nombre_archivo = 'libros.csv'
    archivo_6 = 'populares.dat'
    bandera_punto_6 = False
    mat = None
    bandera1 = True
    while eleccion != 8:
        eleccion = validacion_eleccion()

        if eleccion == 8:
            print('FIN DEL PROGRAMA')
            break
        # OPCION 1
        elif eleccion == 1:
            print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---CARGA DE DATOS DEL ARCHIVO---')
            if bandera1:
                registro_archivo(nombre_archivo, vec)
                bandera1 = False
            else:
                print('El vector ya fue cargado.')

        elif len(vec) != 0:

            # OPCION 2
            if eleccion == 2:
                print('\n\t\t\t\t\t\t\t\t\t\t\t  ---BUSQUEDA DE LIBRO Y SUMA DE REVISION---')
                opcion = validacion_opcion()
                sumar_revision(vec, opcion)

            # OPCION 3
            elif eleccion == 3:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t\t  ---MENOS VOTADO---')
                mayor_revisiones(vec)

            # OPCION 4
            elif eleccion == 4:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t   ---POPULARIDAD 2000---')
                mat = generar_matriz(vec)
                bandera_punto_6 = True

            # OPCION 5
            elif eleccion == 5:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t\t ---PUBLICACIONES POR DECADA---')
                libro_por_decada(vec)

            # OPCION 6
            elif eleccion == 6:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---GUARDAR POPULARES EN ARCHIVO---')
                if bandera_punto_6:
                    cargar_archivo(mat, archivo_6)
                else:
                    print('La matriz todavia no fue generada...')

            # OPCION 7
            elif eleccion == 7:
                print('\n\t\t\t\t\t\t\t\t\t\t\t\t   ---MOSTRAR ARCHIVO DE POPULARES---')
                mostrar_archivo(archivo_6)
        else:
            print('Todavia no se han cargado datos en el vector de registros.')


if __name__ == '__main__':
    principal()
    print('Autores: GRUPO TP4-G008')
