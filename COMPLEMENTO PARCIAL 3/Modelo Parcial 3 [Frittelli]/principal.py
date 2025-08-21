# Una compañía de servicios agropecuarios desea un programa para procesar los datos de
# los servicios ofrecidos. Por cada servicio se tienen los siguientes datos: el número
# de identificación del servicio, la descripción o nombre del servicio, el tipo de
# servicio (un número entero entre 0 y 14, para indicar por ejemplo: 0: siembra,
# 1: cría de ganado, 2: control de plagas, etc.), el importe a cobrar por ese servicio
# y la cantidad personal afectado a ese servicio. Se desea almacenar la información
# referida a los n servicios en un arreglo de registros de tipo Servicio (definir el
# tipo Servicio y cargar n por teclado). Se pide desarrollar un programa en Python
# controlado por un menú de opciones, que permita gestionar las # siguientes tareas:
#
# 1- Cargar el arreglo pedido con los datos de los n servicios. Valide que el número
#    identificador del servicio sea positivo y que el tipo del servicio esté entre 0
#    y 14. Puede hacer la carga en forma manual, o puede generar los datos en forma
#    automática (con valores aleatorios) o puede disponer de ambas técnicas si lo
#    desea. Pero al menos una debe programar.
#
# 2- Mostrar todos los datos de todos los servicios, en un listado ordenado de mayor a
#    menor según los números de identificación de esos servicios.
#
# 3- Determinar y mostrar la cantidad de servicios que se ofrecen de cada tipo posible
#    de servicio (un contador para los servicios tipo 0, otro para el tipo 1, etc.) En
#    total, 15 contadores usando un vector de conteo.
#
# 4- Determinar si existe un servicio cuya descripción sea igual a d y que tenga afectado
#    p cantidad de personas o más, siendo d y p dos valores que se cargan por teclado.
#    Si existe, mostrar sus datos. Si no existe, informar con un mensaje. Si existe más
#    de un registro que coincida con esos parámetros de búsqueda, debe mostrar sólo el
#    primero que encuentre.

import servicio
import random


def validate(inf):
    n = inf
    while n <= inf:
        n = int(input('Valor (mayor a ' + str(inf) + '): '))
        if n <= inf:
            print('Error: se pidio mayor a', inf, '... cargue de nuevo...')
    return n


def validate_type(mn=0, mx=14):
    cod = int(input('Ingrese tipo (>= ' + str(mn) + ' y <= ' + str(mx) + '): '))
    while cod < mn or cod > mx:
        cod = int(input('Error... era >='+str(mn)+' y <='+str(mx)+'). De nuevo: '))
    return cod


def manual_loading():
    print('Ingrese la cantidad de servicios a cargar (mayor a 0)...')
    n = validate(0)
    v = n * [None]

    for i in range(n):
        print('Ingrese el número de identificación (mayor a cero)...')
        num = validate(0)

        nom = input('Nombre[' + str(i) + ']: ')

        print('Ingrese el tipo (entre 0 y 14)...')
        cod = validate_type(0, 14)

        print('Ingrese el importe (no negativo)...')
        imp = validate(-1)

        print('Ingrese cantidad de personal (mayor a cero)...')
        cant = validate(0)

        v[i] = servicio.Servicio(num, nom, cod, imp, cant)
        print()

    return v


def random_loading():
    print('Ingrese la cantidad de servicios a cargar en forma automática (mayor a 0)...')
    n = validate(0)
    v = n * [None]

    for i in range(n):
        num = random.randint(0, 1000) + i
        nom = "Servicio " + str(i)
        cod = random.randint(0, 14)
        imp = round(random.random() * 20000, 2)
        cant = random.randint(1, 20)
        v[i] = servicio.Servicio(num, nom, cod, imp, cant)

    return v


def display(v):
    n = len(v)
    for i in range(n-1):
        for j in range(i+1, n):
            if v[i].numero > v[j].numero:
                v[i], v[j] = v[j], v[i]

    print('Listado ordenado...')
    for i in range(n):
        servicio.write(v[i])
        # print(servicio.to_string(v[i]))


def count(v):
    c = [0] * 15

    n = len(v)
    for i in range(n):
        ind = v[i].tipo
        c[ind] += 1
        # c[v[i].tipo] += 1

    print('Cantidad de servicios tipo:')
    for r in range(15):
        if c[r] != 0:
            print('Tipo de servicio', r, 'Cantidad de apariciones:', c[r])


def search(v):
    d = input('Nombre a buscar: ')
    p = int(input('Cantidad de personas que debe tener: '))

    n = len(v)
    for i in range(n):
        if v[i].nombre == d and v[i].cantidad >= p:
            print('Encontrado...')
            servicio.write(v[i])
            # print(servicio.to_string(v[i]))
            return
    print('No existe un servicio que concuerde con ese criterio...')


def main():
    v = []
    opc = 0
    while opc != 5:
        print('\nMenú de opciones:')
        print('1. Cargar servicios')
        print('2. Mostrar servicios ordenados por número')
        print('3. Contar servicios por tipo')
        print('4. Buscar servicio')
        print('5. Salir')

        opc = int(input('Ingrese su eleccion: '))

        if opc == 1:
            tipo = int(input("Ingrese 1 para carga manual, o 2 para automática: "))
            if tipo == 1:
                v = manual_loading()
            elif tipo == 2:
                v = random_loading()
            else:
                print("Tipo de carga inválido...")

        elif opc == 2:
            if len(v) != 0:
                display(v)
            else:
                print('No  hay datos cargados...')

        elif opc == 3:
            if len(v) != 0:
                count(v)
            else:
                print('No  hay datos cargados...')

        elif opc == 4:
            if len(v) != 0:
                search(v)
            else:
                print('No  hay datos cargados...')

        elif opc == 5:
            print("--- Programa finalizado ---")


if __name__ == '__main__':
    main()
