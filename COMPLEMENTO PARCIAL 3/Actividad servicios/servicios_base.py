"""Enunciado:
Una compañía de servicios agropecuarios desea un programa para procesar los datos de los servicios
ofrecidos. Por cada servicio se tienen los siguientes datos: el número de identificación del servicio, la
descripción o nombre del servicio, el tipo de servicios (un número entero entre 0 y 14, para indicar por
ejemplo: 0: siembra, 1: cría de ganado, 2: control de plagas, etc.), el importe a cobrar por ese servicio y la
cantidad personal afectado a ese servicio. Se desea almacenar la información referida a los n servicios en
un arreglo de registros de tipo Servicio (definir el tipo Servicio y cargar n por teclado).
Se pide desarrollar un programa en Python controlado por un menú de opciones, que permita gestionar
las siguientes tareas:
1- Cargar el arreglo pedido con los datos de los n servicios. Valide que el número identificador del
servicio sea positivo y que el tipo del servicio esté entre 0 y 14. Puede hacer la carga en forma
manual, o puede generar los datos en forma automática (con valores aleatorios) o puede
disponer de ambas técnicas si lo desea. Pero al menos una debe programar.
2- Mostrar todos los datos de todos los servicios, en un listado ordenado de mayor a menor según
los números de identificación de esos servicios.
3- Determinar y mostrar la cantidad de servicios que se ofrecen de cada tipo posible de servicio (un
contador para los servicios tipo 0, otro para el tipo 1, etc.) En total, 15 contadores usando un
vector de conteo.
4- Determinar si existe un servicio cuya descripción sea igual a d y que tenga afectado p cantidad de
personas o más, siendo d y p dos valores que se cargan por teclado. Si existe, mostrar sus datos. Si
no existe, informar con un mensaje. Si existe más de un registro que coincida con esos
parámetros de búsqueda, debe mostrar sólo el primero que encuentre.
"""

#seccion de importacion
import random
from soporte_servicios import *

#------------------------------------------------------------------------------------
def mostrar_menu():
    print("Opcion 1: Crear y cargar el vector ")
    print("Opcion 2: Ordenar y mostrar el vector")
    print("Opcion 3: Generar y mostrar vector de conteo")
    print("Opcion 4: buscar y mostrar por descripcion y cantidad")
    print("Opcion 5: Salir")


#funcion general
def test():
    #crear arreglo de servicios
    vec = []

    #hacer menu de opciones
    #declara una variable de opcion
    op = 0
    while op != 5:
        #mostrar opciones del menu
        mostrar_menu()

        #ingrese opcion
        op = int(input ("Ingrese la opcion: "))

        #validar y ejecutar las opciones
        if op == 1:
            #cargar el vector
            carga = int(input("Carga manual o automatica? (1-manual 2-automatica)"))
            if carga == 1:
                vec = cargar_manual()
            else:
                vec = cargar_automatica()
        if op == 2:
            if vec != []:
                pass
            else:
                print("Vector vacio, elija la opción 1")
        if op == 3:
            if vec != []:
                pass
            else:
                print("Vector vacio, elija la opción 1")
        if op == 4:
            if vec != []:
                pass
            else:
                print("Vector vacio, elija la opción 1")

        if op == 5:
            print("Salimos del programa")

#invocacion a la funcion general
if __name__ == '__main__':
    test()
