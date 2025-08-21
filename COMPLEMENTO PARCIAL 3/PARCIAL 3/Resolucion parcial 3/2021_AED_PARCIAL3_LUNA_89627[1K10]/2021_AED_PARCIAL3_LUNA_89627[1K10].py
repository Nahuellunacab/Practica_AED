"""
Un parque de diversiones, desea un programa para procesar los datos de los juegos que tiene disponible.
Por cada Juego se tienen los siguientes datos: código de identificación del juego, nombre del juego,
el precio de la entrada, la edad mínima para subir al juego y el sector donde se encuentra dentro del
parque (un valor entre 0 y 7 ambos incluidos, de la forma 0: Norte, 1: Noroeste, 2: Noreste, etc.).
Se desea almacenar la información referida a los n juegos en un arreglo de registros de tipo Juego
(definir el tipo Juego y cargar n por teclado).

Se pide desarrollar un programa en Python controlado por un menú de opciones y que posea como mínimo dos módulos,
que permita gestionar las siguientes tareas:

1- Cargar el arreglo pedido con los datos de las n juegos. Valide que el tipo de juego sea un valor entre 0 y 7
(ambos incluidos). Puede hacer la carga en forma manual, o puede generar los datos en forma automática
(con valores aleatorios) o puede disponer de ambas técnicas si lo desea. Pero al menos una debe programar.

2- Mostrar todos los datos de los juegos cuya edad mínima sea superior a un valor x, siendo x un valor que se carga
por teclado, en un listado ordenado de menor a mayor por código de identificación de juego.

3- Usando el arreglo creado en el punto 1, determine la cantidad de juegos disponibles en cada sector del parque.
En total, 8 contadores usando un vector de conteo. Muestre sólo los resultados de los 5 primeros sectores.

4- De entre todas las edades mínimas del arreglo, determinar y mostrar la mayor. Luego muestre la cantidad de juegos
que tienen esa mayor edad mínima.

5- Determinar si existe un juego cuyo nombre sea iguala nom (que se carga por teclado) y su precio sea un valor entre
a y b (siendo a y b valores que también se cargan por teclado). Si existe, mostrar sus datos. Si no existe, informar
con un mensaje. Si existe más de un registro que coincida con esos parámetros de búsqueda, debe mostrar sólo el primero
que encuentre.
"""
__Author__ = 'Luna, Angel Nahuel. [89627]'

#OK
from SOPORTE_LUNA import *


#OK
def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\tPARCIAL N°3')
    print('~' * 140)
#OK
    juegos = []
    eleccion = 0
#OK
    while eleccion != 6:
        menuOpciones()
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('-' * 140)
        if eleccion == 6:
            print('FIN DEL PROGRAMA...')
            print('AUTOR:', __Author__)
            break

        elif eleccion == 1:
            print('\t\t\t\t\t\t\t\t\t\t\t\t\t\tCARGA DE DATOS')
            print('Se realiza una carga de datos automatica.')
#OK
            n = validacionPositivo()
#OK
            cargaAutomatica(n, juegos)
            print('Carga realizada con exito')
            print('-' * 140)

        elif eleccion == 2:
            print('\t\t\t\t\t\t\t\t\t\t\t\t\t\tMUESTRA DE DATOS CARGADOS PARA DETERMINADA EDAD')
#OK
            edad = int(input('Ingrese la edad que deseea buscar en el registro: '))
#OK
            ordenPorID(juegos)
            print('Los juegos mayores a la edad seleccionada son:')
#OK
            if len(juegos) != 0:
#TIENE QUE RECORRER TODOS LOS REGISTROS
                for i in range(len(juegos) - 1):
#OK
                    if juegos[i].edad > edad:
#OK
                        print(to_string(juegos[i]))

            else:
#OK
                print('Todavia no se cargaron datos en el registro')
            print('-' * 140)

        elif eleccion == 3:
            print('\t\t\t\t\t\t\t\t\t\t\t\t\t\tCANTIDAD DE JUEGOS POR SECTOR')
            if len(juegos) != 0:
#OK
                mostrarVectorConteo(juegos)
            else:
                print('Todavia no se cargaron datos en el registro')
            print('-' * 140)
        elif eleccion == 4:
            print('\t\t\t\t\t\t\t\t\t\t\t\t\t\tJUEGO CON MAYOR EDAD')
            if len(juegos) != 0:
#OK
                mayor = edadMayor(juegos)
#OK
                print('La mayor edad de juegos es: ', mayor, 'Años')
                print('Juegos con esa edad: ')
#TIENE QUE RECORRER TODOS LOS REGISTROS
                for i in range(len(juegos) - 1):
#OK
                    if juegos[i].edad == mayor:
#TIENE QUE CONTAR
                        print(to_string(juegos[i]))

            else:
                print('Todavia no se cargaron datos en el registro')
            print('-' * 140)

        elif eleccion == 5:
            print('\t\t\t\t\t\t\t\t\t\t\t\t\t\tBUSQUEDA ESPECIFICA')
            if len(juegos) != 0:
#OK
                nom = input('Ingrese el nombre del juego que desee buscar: ')
#OK
                a = int(input('Ingrese el valor minimo del intervalo: '))
                while a <= 0:
                    print('Error el numero debe ser mayor a 0.')
                    a = int(input('Ingrese el valor minimo del intervalo: '))

#OK
                b = int(input('Ingrese el valor maximo del intervalo: '))
                while b <= 0 and b < a:
                    print('error el numero debe ser mayor al valor minimo del intervalo.')
                    b = int(input('Ingrese el valor maximo del intervalo: '))
#OK
                vec_parcial = []
#OK
                for i in range(len(juegos) - 1):
#OK
                    if juegos[i].nombre == nom and a < juegos[i].precio < b:
#ES UNA BUSQUEDA UNICA, NO TIENE QUE ALMACENAR TODOS LOS RESULTADOS, CUANDO ENCUENTRA CORTA LA BUSQUEDA
                        vec_parcial.append(juegos[i])
                if len(vec_parcial) != 0:
                    print('El juego que cumple con la condicion es:')
                    print(to_string(vec_parcial[0]))
                else:
                    print('No hay ningun juego que cumpla con las condiciones establecidas.')

            else:
                print('Todavia no se cargaron datos en el registro')
            print('-' * 140)
        else:
            print('El numero que ingreso no pertenece a ninguna opcion.')
            print('-' * 140)

#OK

if __name__ == '__main__':
    principal()
