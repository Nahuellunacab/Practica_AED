from soporteD import *


def principal():
    vec = []
    eleccion = 0
    nombre_archivo = 'daniel_archiv'

    while eleccion != 8:
        eleccion = validar_e()

        if eleccion == 1:
            print('CARGA DE DATOS EN VECTOR DE REGISTROS')

            cant = validar_carga_datos()

            carga_registros(vec, cant)

        elif eleccion != 1 and len(vec) != 0:
            if eleccion == 2:
                print('MOSTRAR VECTOR DE REGISTROS')
                mostrar_vector_registros(vec)

            elif eleccion == 3:
                print('GENERACION DE ARCHIVO BINARIO')
                p = validar_p()
                generar_archivo_binario(p, vec, nombre_archivo)

            elif eleccion == 4:
                print('MOSTRAR ARCHIVO BINARIO')
                mostrar_archivo(nombre_archivo)

            elif eleccion == 5:
                print('DETERMINAR LA EXISTENCIA DE UN ARREGLO')
                cod = validar_cod()
                r = busqueda_BinariaID(vec, cod)
                if r < 0:
                    print('No se encontro el registro buscado')
                else:
                    print('Registro encontrado, a continuacion se muestra: ')
                    print(vec[r])

            elif eleccion == 6:
                


        else:
            print('Todavia no se cargaron datos en el vector de registros, por favor realize el punto 1.')


if __name__ == '__main__':
    principal()
