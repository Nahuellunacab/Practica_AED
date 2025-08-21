"""
    Una entidad deportiva desea manejar la información de los socios. Se solicita
    confeccionar un programa que permita generar y consultar datos. Los socios
    poseen los siguientes datos: numero, nombre, tipo (1-niño, 2-joven, 3-adulto) y
    actividad (1. basket, 2. tenis, 3. patin). Se pide:

    0. Crear el tipo Socio, con las funciones básicas de carga y visualización y hacer
       un menú de opciones para invocar a las funciones de los siguientes puntos.
    1. Cargar los socios por teclado y grabarlos en un vector, el vector debe
       mantenerse ordenado por número de socio: cada registro debe insertarse en
       el lugar correcto cuando se agrega al vector.
    2. Mostrar el vector de socios.
    3. Generar y mostrar una matriz que cuente los socios por tipo y actividad.
    4. Recorriendo el vector grabarlos en un archivo llamado socios.dat.
    5. Mostrar el archivo socios.dat.
    6. Recorriendo el archivo, buscar un socio por su número, si lo encuentra
       mostrar sus datos, si no se encuentra informar.
    7. Recorriendo el archivo, crear en memoria otro vector que contenga solo los
       socios que sean de tipo niño, al final mostrarlo.
"""
from soporte import *


def principal():
    vector_datos = []
    eleccion = 0
    while eleccion != 7:
        # Menu de opciones
        print('MENU DE OPCIONES\n'
              '1 - Cargar datos en vector.\n'
              '2 - Mostrar datos del vector.\n'
              '3 - Generar matriz de conteo.\n'
              '4 - Cargar datos en archivos socios.dat.\n'
              '5 - Mostrar el archivo socios.dat.\n'
              '6 - Recorrer archivo buscando socio por numero.\n'
              '7 - Recorrer archivo y crear en memoria otro vector que contenga\n'
              '    solo los socios que sean de tipo niños.\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('-' * 100)

        if eleccion == 7:
            break
        elif eleccion == 1:
            print('\t\t\t\t\t\t\tCARGA DE DATOS DE SOCIOS')
            cantidad = int(input('Ingrese la cantidad de socios que desee cargar: '))
            carga_datos(vector_datos, cantidad)

        elif eleccion == 2:
            n = len(vector_datos)
            for i in range(n):
                print(to_string(vector_datos[i]))
                print('~' * 50)
        elif eleccion == 3:
            pass
        elif eleccion == 4:
            pass
        elif eleccion == 5:
            pass
        elif eleccion == 6:
            pass
        elif eleccion == 7:
            pass
        else:
            print('La opcion que ingreso es incorrecta por favor seleccione una correctamente.')


if __name__ == '__main__':
    principal()
