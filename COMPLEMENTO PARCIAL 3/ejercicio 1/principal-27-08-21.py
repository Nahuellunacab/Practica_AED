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
# import modulo              #llamada: modulo.validar_n()
from modulo import *  # llamada: validar_n()


# mostrar la sopciones del menu
def mostrar_menu():
    print('Menu de opciones')
    print('-' * 20)
    print('1. Cargar el vector')
    print('2. Vector ordenado')
    print('3. Stock de cada tipo de prenda')
    print('4. Prenda con mayor precio')
    print('5. Busqueda por descripcion')
    print('6. busqueda por tipo de prenda')
    print('0. Finaliza el programa')


def main():
    # funcion principal
    vec = []
    # menu de opciones
    opcion = 1
    # ciclo de menu
    while opcion != 0:
        # mostrar opciones de menu
        mostrar_menu()
        # pedir la eleccion del usuario
        opcion = int(input('Ingrese su opción: '))

        # analizar la elección, utilizamos el condicional if-elif
        # en cada seleccion accionar o invocar a una funcion
        if opcion == 1:
            # cargar el vector
            n = validar_cantidad_elementos()

            # elige la forma de carga
            carga = input('Carga automática (S/N)?: ')
            if carga.upper() == 'S':
                vec = cargar_automatica(n, vec)
            else:
                vec = cargar_manual(n, vec)

        elif opcion == 2:
            if vec != []:
                # mostrar en forma ordenada de menor a mayor por tipo de prenda
                ordenar(vec)
                mostrar(vec)
            else:
                print('Debe cargar el vector de prendas antes')
        elif opcion == 3:
            if vec != []:
                conteo = contar_por_tipo(vec)
                # muestra todos los datos
                print(conteo)
                # muestra solo los diferentes de 0
                print('[', end=' ')
                for numero in conteo:
                    if numero > 0:
                        print(numero, end=' ')
                print(']\n')

            else:
                print('Debe cargar el vector de prendas antes')
        elif opcion == 4:
            if vec != []:
                mayor = mayor_prenda(vec)
                print('La prenda con el mayor precio es: ', mayor)
            else:
                print('Debe cargar el vector de prendas antes')
        elif opcion == 5:
            if vec != []:
                descripcion = input('Ingrese una descripcion a buscar: ')
                # tiene un vector de resultados o vacio
                vec_prendas = buscar_descripcion(vec, descripcion)
                if vec_prendas != []:
                    for i in range(len(vec_prendas)):
                        print(to_string(vec_prendas[i]), end=' ')
                        valoracion = vec_prendas[i].cantidad * vec_prendas[i].precio
                        print('- Valoracion de stock: ', valoracion)
                else:
                    print('No se encontro ninguna prenda con esa descripcion')
            else:
                print('Debe cargar el vector de prendas antes')
        elif opcion == 6:
            if vec != []:
                print('Buscar un tipo de prenda')
                tipo = validar_tipo()
                # tiene la prenda encontrada o None si no lo encontro
                res = buscar_tipo_secuencial(vec, tipo)
                if res != None:
                    print('Encontro la prenda: ', to_string(res))
                else:
                    print('NO se encontro la prenda con ese tipo')

            else:
                print('Debe cargar el vector de prendas antes')
        elif opcion == 0:
            print('Fin del programa')
        else:
            print('Opcion incorrecta, vuelva a ingresar')


if __name__ == '__main__':
    main()
