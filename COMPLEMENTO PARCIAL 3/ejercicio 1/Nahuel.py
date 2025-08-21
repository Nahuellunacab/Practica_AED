"""
Una tienda dedicada a la venta de ropa para niños, desea un programa para procesar los
datos de sus prendas. Por cada prenda se tienen los siguientes datos:
número de identificación de la prenda, la descripción de la prenda,
el precio de la prenda, la cantidad en stock de la prenda y el tipo de prenda
(un valor entre 0 y 14 ambos incluidos, de la forma 0: Remera, 1: Pantalón, 2: Buzo, etc.).
Se desea almacenar la información referida a las n prendas en un arreglo de
 registros de tipo Prenda (definir el tipo Prenda y cargar n por teclado).
Se pide desarrollar un programa en Python controlado por un menú de opciones,
que permita gestionar las siguientes tareas:

1.	Cargar el arreglo pedido con los datos de las n prendas.
Valide que el tipo de prenda sea un valor entre 0 y 14 (ambos incluidos).
Puede hacer la carga en forma manual, o puede generar los datos en forma automática
(con valores aleatorios) o puede disponer de ambas técnicas si lo desea.
Pero al menos una debe programar.

2.	Mostrar todos los datos de las prendas, en un listado ordenado de menor a mayor
según el tipo de prenda. (ordenamiento, de menor  mayor con criterio de tipo de prenda)

3.	Usando el arreglo creado en el punto 1, determine el stock total que se tiene por
 cada tipo de prenda (o sea, 15 contadores).
 Muestre sólo los resultados mayores a 0. (vector de conteo)

4.	Determinar la prenda que posee el mayor precio y mostrar sus datos.
Si existe más de un registro que posea el mayor precio, mostrar sólo uno.
(buqueda de mayor)

5.	Determinar si existe una prenda cuya descripción sea igual a x,
siendo x un valor que se carga por teclado. Si existe, mostrar sus datos
junto con el importe que representa (stock * precio).
Si no existe, informar con un mensaje.
Si existe más de un registro que coincida con esos parámetros de búsqueda,
debe mostrar todos los que encuentre.
(busqueda multiple)

6.	Determinar si existe una prenda cuya tipo de prenda sea igual a x,
siendo x un valor que se carga por teclado. Si existe, mostrar sus datos.
Si no existe, informar con un mensaje. Solo muestra el primero que encuentra.
(busqueda unica)
"""
from soporte_Nahuel import *


def main():
    prendas = []
    eleccion = 1
    while eleccion != 7:
        mostrarMenuOpciones()
        eleccion = int(input('Ingrese su opcion que desea elegir: '))
        if eleccion == 1:
            n = validacionCantidadElementos()
            cargaAutomatica(prendas, n)

            print('La carga automatica fue realizada con exito.')
            print()
        if eleccion == 2:
            print('STOCK DE PRENDAS')
            if len(prendas) != 0:
                ordenamientoPorTipo(prendas)
                for i in range(len(prendas)):
                    print(mostrarStock(prendas[i]))
            else:
                print('Todavia no hay prendas cargadas en stock.')

        if eleccion == 3:
            print('STOCK POR TIPO DE PRENDA')
            if len(prendas) != 0:
                conteo = conteoPorTipo(prendas)
                muestraConteoPorTipo(conteo)
            else:
                print('Todavia no hay prendas cargadas en stock.')

        if eleccion == 4:
            print('PRENDA DE MAYOR VALOR')
            if len(prendas) != 0:
                mayor = busquedaMayorPrecio(prendas)
                print('La prenda con mayor precio es:', mayor)

            else:
                print('Todavia no hay prendas cargadas en stock.')

        if eleccion == 5:
            if len(prendas) != 0:
                print('CONSULTA POR DESCRIPCION')

            else:
                print('Todavia no hay libros cargados en stock.')
        print('~' * 100)


if __name__ == '__main__':
    main()
