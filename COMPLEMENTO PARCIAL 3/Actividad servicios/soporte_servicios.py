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

# seccion de importacion
import random


# ------------------------------------------------------------------------------------
# declaracion de la clase o tipo registro
class Servicio:
    def __init__(self, numero, nombre, tipo, importe, cantidad):
        self.numero = numero
        self.nombre = nombre
        self.tipo = tipo
        self.importe = importe
        self.cantidad = cantidad


# mostrar o retornar el valor del registro
# retornar una cadena con todos los datos del servicio
def to_string(servicio):
    res = ''
    res += '\n Numero: ' + str(servicio.numero)
    res += ' - Nombre: ' + str(servicio.nombre)
    res += ' - Tipo: ' + str(servicio.tipo)
    res += ' - Importe: ' + str(round(servicio.importe, 2))
    res += ' - Cantidad: ' + str(servicio.cantidad)
    return res


# imprime los campos de la variable registro
def write(servicio):
    print('\n Numero: ' + str(servicio.numero) + ' - Nombre: ' + str(servicio.nombre) + ' - Tipo: ' + str(servicio.tipo)
          + ' - Importe: ' + str(round(servicio.importe, 2)) + ' - Cantidad: ' + str(servicio.cantidad))


# ------------------------------------------------------------------------------------------------

# funciones para validar
def validar_positivo(mensaje):
    n = int(input(mensaje))
    while n <= 0:
        n = int(input("ERROR!!!" + mensaje))
    return n


def validar_entre_numeros(num1, num2, mensaje):
    n = int(input(mensaje))

    while n < num1 or n > num2:
        n = int(input("ERROR!!!" + mensaje))

    return n


# funciones pedidas
def cargar_manual(n):
    # crea el vector
    vec = [None] * n

    for i in range(n):
        # cargar datos del servicio
        num = validar_positivo('numero: ')
        nom = input('nombre: ')
        tipo = validar_entre_numeros(0, 14, 'tipo: ')
        importe = float(input('importe: '))
        cant = int(input('cantidad: '))

        # crear el servicio
        s = Servicio(num, nom, tipo, importe, cant)

        # asignar el servicio al vector
        vec[i] = s

    # retorna el vector creado
    return vec


def cargar_automatica(n):
    # crea el vector
    vec = [None] * n
    nombres = ("servicio1", "servicio2", "servicio3", "servicio4", "servicio5")

    for i in range(n):
        # cargar datos del servicio
        num = (i + 1)  # random.randint(1, 1000)
        nom = random.choice(nombres)
        tipo = random.randint(0, 14)
        importe = random.random() * 1000  # random.uniform(100, 2000)
        cant = random.randint(1, 100)

        # crear el servicio
        s = Servicio(num, nom, tipo, importe, cant)

        # asignar el servicio al vector
        vec[i] = s

    # retorna el vector creado
    return vec


# punto2
def mostrar_vector(vec):
    # recorre el vector
    for i in range(len(vec)):
        # muestra la cadena retornada por to_string con los datos del registro servicio
        print(to_string(vec[i]))

        # segunda forma para invocar el write
        # write(vec[i])
        # NOOOOOOOOO esta mallllll print(write(vec[i]))

        # NOOOOOOO, porque se muestra solo la direccion de referencia del servicio
        # print(vec[i])

        # una tercera forma de mostrar los datos del vector
        # print('\n Numero: '+str(vec[i].numero)+' - Nombre: '+str(vec[i].nombre)+ ' - Tipo: '+str(vec[i].tipo)
        #  + ' - Importe: '+str(round(vec[i].importe,2))+ ' - Cantidad: '+str(vec[i].cantidad))

        # solo muestra numero y nombre
        # print('\n Numero: '+str(vec[i].numero)+' - Nombre: '+str(vec[i].nombre))


# funcion que ordena el vector de servicios
# ordenar de mayor a menor por numero de identificacion
def ordenar(vec):
    # seleccion directa
    n = len(vec)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if vec[i].numero < vec[j].numero:
                vec[i], vec[j] = vec[j], vec[i]

    return vec


# punto3
"""
3- Determinar y mostrar la cantidad de servicios que se ofrecen de cada tipo posible de servicio (un
contador para los servicios tipo 0, otro para el tipo 1, etc.) En total, 15 contadores usando un
vector de conteo.
"""


# aplicar vector de conteo
def contar_por_tipo(vec):
    # crear el vector de 15 contadores
    vec_conteo = [0] * 15

    # cargar el vector de 15 contadores
    # recorrer el vector de servicios y considerar el tipo de servicio
    for i in range(len(vec)):
        tipo = vec[i].tipo
        # vector de conteo se asocia con el tipo por su indice
        vec_conteo[tipo] += 1

    # for servicio in vec:
    #    tipo = servicio.tipo
    #    vec_conteo[tipo] += 1

    return vec_conteo


# punto4
"""
Determinar si existe un servicio cuya descripción sea igual a d y 
que tenga afectado p cantidad de personas o más, siendo d y p dos valores 
que se cargan por teclado. Si existe, mostrar sus datos. Si
no existe, informar con un mensaje. Si existe más de un registro que coincida con esos
parámetros de búsqueda, debe mostrar sólo el primero que encuentre.
#BUSQUEDA UNICA, SECUENCIAL
"""


def buscar_descripcion_unica(vec, d, p):
    res = None

    for i in range(len(vec)):
        if vec[i].nombre == d and vec[i].cantidad >= p:
            res = vec[i]
            # opcion2: print(to_string(vec[i]))
            break
            # opcion3: return res en lugar de break
    # opcion2:
    # if res is None:
    # print('NO se encontro')
    # en opcion 1 o 3 va obligado
    return res


# con busqueda multiple
def buscar_descripcion_multiple(vec, d, p):
    res = []

    for i in range(len(vec)):
        if vec[i].nombre == d and vec[i].cantidad >= p:
            res.append(vec[i])

    return res


# buscar el servicio que cumpla las dos condiciones anteriores y sea tenga
# la mayor cantidad
def buscar_mayor(vec):
    mayor_cantidad = vec[0].cantidad
    mayor_servicio = vec[0]

    for i in range(len(vec)):
        if vec[i].cantidad > mayor_cantidad:
            mayor_cantidad = vec[i].cantidad
            mayor_servicio = vec[i]

    return mayor_servicio


# buscar con las condiciones del punto 4 pero con la mayor cantidad
def buscar_descripcion_multiple_cantidad(vec, d, p):
    busqueda = False
    mayor_cantidad = None
    mayor_servicio = None

    for i in range(len(vec)):
        if vec[i].nombre == d and vec[i].cantidad >= p:
            if (busqueda is False) or (vec[i].cantidad > mayor_cantidad):
                mayor_cantidad = vec[i].cantidad
                mayor_servicio = vec[i]
                busqueda = True

    return mayor_servicio
