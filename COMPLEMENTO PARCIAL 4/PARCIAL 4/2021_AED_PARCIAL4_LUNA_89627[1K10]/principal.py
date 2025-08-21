"""
Una empresa que se dedica a la fabricación de juguetes didácticos desea un programa para procesar los datos de los
juguetes que comercializa. Para cada juguete se registran los siguientes datos: código de identificación (un entero),
nombre del juguete (una cadena), costo de fabricación del juguete, tipo de juguete (un valor entre 0 y 7
por ejemplo: 0: de construcción 1: de grupo) y tipo de material usado para su fabricación (un valor entre 0 y 15
por ejemplo: 0: Goma Eva 1: Plástico, etc.). Se pide definir un tipo registro Juguete con los campos que se indicaron,
y un programa completo con menú de opciones para hacer lo siguiente:

1- Cargar un arreglo de registros con los datos de n juguetes de manera que en todo momento se mantenga ordenado por
el costo de los juguetes. Para esto debe utilizar el algoritmo de inserción ordenada con búsqueda binaria (se
considerará directamente incorrecta la solución basada en cargar el arreglo completo y ordenarlo al final, o aplicar
el algoritmo de inserción ordenada, pero con búsqueda secuencial). Valide que el tipo de juguete y el material de
fabricación estén dentro de los valores descriptos y recuerde que estos son números enteros. Puede hacer la carga en
forma manual, o puede generar los datos en forma automática (con valores aleatorios) (pero si hace carga manual, TODA
la carga debe ser manual, y si la hace automática entonces TODA debe ser automática).

2- Mostrar el vector a razón de un registro por línea, pero solo muestra aquellos juguetes cuyo tipo material de
fabricación usado sea 1, 5 o 6.

3- Buscar en el arreglo creado en el punto 1 un registro en el cual el nombre del juguete sea igual a nom (cargar nom
por teclado). Si existe, mostrar por pantalla solo su código de identificación, el costo del juguete y el tipo de
juguete. Si no existe, informar con un mensaje. La búsqueda debe detenerse al encontrar el primer registro que
coincida con el patrón pedido.

4- A partir del arreglo creado en el punto 1, crear un archivo de registros en el cual se copien los datos de todos
los registros cuyo tipo de juguete sea 4 o 6 y el costo del mismo sea superior a un valor x que debe ser ingresado
por teclado.

5- Mostrar los registros del archivo creado en el punto 4, pero solo aquellos cuyo tipo de material usado sea inferior
a un valor t, que debe ser ingresado por teclado. Mostrar a razón de un registro por línea en la pantalla.
"""

# importaciones
from soporte import *


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tPARCIAL 4')
    eleccion = 0
    vec = []
    nombre_archivo = 'Archivo.dat'
    while eleccion != 6:
        eleccion = validacion_eleccion()
        if eleccion == 6:
            print('FIN DEL PROGRAMA')
            break
        elif eleccion == 1:
            print('\t\t\t\t\t\t\t\t\t\t\t\t\tCARGA DE DATOS')
            # Se valida la cantidad de datos que se quieren cargar.
            n = validacion_N()
            # Carga de datos automatica.
            carga_De_Datos(vec, n)
        elif len(vec) != 0:

            if eleccion == 2:
                print('\t\t\t\t\t\t\t\t\t\t\t\t\tMOSTRAR DATOS')
                print('A continuacion se muestran los datos cargados en el vector de registros \n'
                      'cuyo tipo de material sea del tipo 1, 5 o 6')
                print('<>' * 70)
                mostrar_datos(vec)

            elif eleccion == 3:
                print('\t\t\t\t\t\t\t\t\t\t\t\t\tBUSQUEDA POR NOMBRE')

                n = input('Ingrese el nombre del juguete que desea buscar: ')
                busqueda_Por_Nombre(vec, n)

            elif eleccion == 4:
                print('\t\t\t\t\t\t\t\t\t\t\t\t\tCREAR Y CARGAR DATOS EN ARCHIVO')
                print('En este punto se cargaran en un archivo los registros que sean de tipo juguete 4 o 6 y\n'
                      'que el costo sea mayor a un monto x que a continuacion usted ingresara.')
                print('<>' * 70)

                # Se carga por teclado el monto x
                x = validacion_x()
                # Se crea y se cargan los datos en el archivo.
                crear_Archivo(vec, x, nombre_archivo)

            elif eleccion == 5:
                print('\t\t\t\t\t\t\t\t\t\t\t\t\tMOSTRAR ARCHIVO')
                print('En este punto se van a imprimir los registros guardados en el archivo los cuales tengan\n'
                      'el tipo de material menor al tipo que usted ingrese a continuacion.')
                print('<>' * 70)

                # Se valida el tipo de material ingresado por teclado
                t = validacion_t()
                # Se muestra el archivo binario
                mostrar_Archivo(nombre_archivo, t)
        else:
            print('Todavia no hay datos cargados en el vector de registros.')


if __name__ == '__main__':
    principal()
