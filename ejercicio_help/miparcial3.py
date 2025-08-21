# Una perfumería desea un programa que procese los datos de las ventas que realiza.
# En cada Venta se registran los siguientes datos: el número de factura, importe de
# la factura, el tipo de factura (A, B, C o E), el apellido de la persona que realiza
# la compra, y el tipo del perfume vendido (un número entero para indicar su marca, entre 1 y
# 17, por ejemplo: 1: Chanel, 2: Paco Rabanne, etc.). Se desea almacenar la información referida
# a las ventas que realiza la perfumería en un arreglo de registros de tipo Venta
# (definir el tipo Venta y cargar n por teclado).

# Se pide desarrollar un programa en Python controlado por un menú de opciones y que posea
# como mínimo dos módulos, que permita gestionar las siguientes tareas:

# 1- Cargar el arreglo pedido con los datos de n ventas realizadas. Valide que el importe
# de la factura sea mayor a 0 y menor a 200000. Valide que el tipo de factura sea alguno
# de los tipos válidos: A, B, C o E, y valide también que el tipo de perfume sea un número
# entero entre 1 y 17 ambos incluidos. Puede hacer la carga en forma manual, o puede generar
# los datos en forma automática (con valores aleatorios) o puede disponer de ambas técnicas si
# lo desea. Pero al menos una debe programar.

# 2- Mostrar todos los datos de las ventas cuyo importe de factura sea mayor a x y el tipo de
# la factura sea distinto de t (x y t son valores que se cargan por teclado). El listado debe
# salir ordenado de mayor a menor según los apellidos de las personas que realizaron la compra.

# 3- Determinar y mostrar el importe total facturado para cada uno de los 17 tipos posibles
# pero informe por pantalla solamente el total facturado correspondiente al tipo de perfume z
# (cargar el número z por teclado).

# 4- Mostrar por pantalla el número de factura y el importe, de todas las ventas cuyo tipo de
# perfume se encuentre entre 5 y 12 y que no sean con factura de tipo C. Si no existe ninguna
# venta que cumpla con ese criterio informarlo por pantalla.

# 5- Determinar si existe una venta cuyo número de factura sea igual a n (cargar n por teclado)
# y cuyo importe de factura sea menor a a un valor p que se carga por teclado. Si existe, mostrar
# todos sus datos. Si no existe, informar con un mensaje. Si existe más de un registro que coincida
# con esos parámetros de búsqueda, debe mostrar solo el primero que encuentre.

from p3modulo import *


def test():
    op = -1
    p1 = False
    perfumes = []

    while op != 5:
        print("elija una opcion")
        print("1. cargar el arreglo")
        print("2. mostrar los datos ordenados")
        print("3. mostrar importe total")
        print("4. mostrar ventas con datos pedidos ")
        print("5. busqueda")
        print("6. salir")
        op = int(input("ingrese numero de opcion:"))
        print('_' * 140)
        if op == 1:
            p1 = True
            n = validate(0)
            perfumes = [None] * n
            # read(perfumes)      # Carga manual comentada
            carga_Automatica(perfumes)
        elif op == 2:
            # 2- Mostrar todos los datos de las ventas cuyo importe de factura sea mayor a x y el tipo de
            # la factura sea distinto de t (x y t son valores que se cargan por teclado). El listado debe
            # salir ordenado de mayor a menor según los apellidos de las personas que realizaron la compra.
            if p1 == True:
                ordenar(perfumes)
                x = float(input("ingresar el importe de factura a comparar:"))
                t = input("ingresar el tipo de factura a comparar:")

                res = busqueda(perfumes, x, t)
                if res == None:
                    print("no se encontro")
                else:
                    print(to_string(res))
            else:
                print("primero debe cargar los insumos")
        elif op == 3:
            # 3- Determinar y mostrar el importe total facturado para cada uno de los 17 tipos posibles
            # pero informe por pantalla solamente el total facturado correspondiente al tipo de perfume z
            # (cargar el número z por teclado).
            if p1 == True:
                """ z = int(input("cargar el tipo de perfume a comparar:"))
                tot = total(perfumes)
                mostrar(perfumes, tot, z)"""
                # FUNCION NUEVA !!!
                importe_Total(perfumes)

            else:
                print("primero debe cargar los insumos")
        elif op == 4:
            # 4- Mostrar por pantalla el número de factura y el importe, de todas las ventas cuyo tipo de
            # perfume se encuentre entre 5 y 12 y que no sean con factura de tipo C. Si no existe ninguna
            # venta que cumpla con ese criterio informarlo por pantalla.

            if p1 == True:

                servicios = busqueda_tipo(perfumes)

                if servicios == []:
                    print("no se ha encontrado")
                else:
                    mostrar_f_i(servicios)
                    print('finish')


            else:
                print("primero debe cargar los insumos")

        elif op == 5:
            # 5- Determinar si existe una venta cuyo número de factura sea igual a n (cargar n por teclado)
            # y cuyo importe de factura sea menor a a un valor p que se carga por teclado. Si existe, mostrar
            # todos sus datos. Si no existe, informar con un mensaje. Si existe más de un registro que coincida
            # con esos parámetros de búsqueda, debe mostrar solo el primero que encuentre.
            if p1 == True:
                pass
            else:
                print("primero debe cargar el vector")
        elif op == 6:
            print("usted ha salido del menu")


if __name__ == "__main__":
    test()
