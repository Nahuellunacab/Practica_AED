# archivo con construcciones y funciones de soporte
import random

"""
Por cada prenda se tienen los siguientes datos:
número de identificación de la prenda, la descripción de la prenda,
el precio de la prenda, la cantidad en stock de la prenda y el tipo de prenda
(un valor entre 0 y 14 ambos incluidos, de la forma 0: Remera, 1: Pantalón, 2: Buzo, etc.).
"""


class Prenda:
    def __init__(self, id, descripcion, precio, cantidad, tipo):
        self.id = id
        self.descripcion = descripcion
        self.precio = precio
        self.cantidad = cantidad
        self.tipo = tipo


def to_string(prenda):
    res = 'Identificador: ' + str(prenda.id)
    res += ' - Descripcion: ' + str(prenda.descripcion)
    res += ' - Precio: ' + str(prenda.precio)
    res += ' - cantidad: ' + str(prenda.cantidad)
    res += ' - tipo: ' + str(prenda.tipo)
    return res


# funciones de validacion
def validar_cantidad_elementos():
    n = int(input('Ingrese la cantidad de elementos del vector (mayor a 0): '))
    while n <= 0:
        n = int(input('ERRRORRRR: Ingrese la cantidad de elementos del vector (mayor a 0): '))
    return n


def validar_tipo():
    t = int(input('Ingrese un tipo (numero entre 0 y 14): '))
    while (t < 0 or t > 14):
        t = int(input('ERRRORRRR: Ingrese un tipo (numero entre 0 y 14): '))
    return t


# funciones de carga
def cargar_manual(n, vec):
    vec = [None] * n
    for i in range(n):
        # cargar la prenda
        id = int(input('Ingrese un identificador: '))
        descripcion = input('Ingrese un descripcion: ')
        precio = float(input('Ingrese un precio: '))
        cantidad = int(input('Ingrese un identificador: '))
        tipo = validar_tipo()

        # crear prenda
        prenda = Prenda(id, descripcion, precio, cantidad, tipo)
        # asignar la prenda al vector
        vec[i] = prenda

    return vec


def cargar_automatica(n, vec):
    descripciones = ("remera", "pantalon", "camisa")
    for i in range(n):
        # generar la prenda
        id = (i + 1)
        descripcion = random.choice(descripciones)
        precio = round(random.uniform(100.0, 25000.0), 2)
        cantidad = random.randint(1, 1000)
        tipo = random.randint(0, 14)

        # crear prenda
        prenda = Prenda(id, descripcion, precio, cantidad, tipo)
        # asignar la prenda al vector
        vec.append(prenda)

    return vec


# funciones para consulta y procesamiento del vector
def mostrar(vec):
    for prenda in vec:
        print(to_string(prenda))


def ordenar(vec):
    n = len(vec)
    for i in range(n - 1):
        for j in range(i + 1, n):
            # comparar por el criterio de orden
            if vec[i].tipo > vec[j].tipo:
                # intercambiar todo el contenido del vector
                vec[i], vec[j] = vec[j], vec[i]


def contar_por_tipo(vec):
    """
    3.	Usando el arreglo creado en el punto 1, determine el stock
    total que se tiene por cada tipo de prenda (o sea, 15 contadores).
    Muestre sólo los resultados mayores a 0.
(VECTOR DE ACUMULACION)

    """

    # generar vector de conteo por tipo de prenda a partir del vector
    conteo = [0] * 15
    # recorrer el vector de prendas
    for i in range(len(vec)):
        # asignar el tipo de prenda, que coincide con el indice del vector de conteo
        tipo = vec[i].tipo  # 0-14
        # cuenta la cantidad de ocurrencias de cada tipo de prenda
        # conteo[tipo] += 1
        # cuenta la cantidad de stock (cantidad) de cada tipo de prenda
        conteo[tipo] += vec[i].cantidad

    return conteo


def mayor_prenda(vec):
    """
    4.	Determinar la prenda que posee el mayor precio y mostrar sus datos.
Si existe más de un registro que posea el mayor precio, mostrar sólo uno.
(buqueda de mayor)
    """
    # inicializa el mayor
    mayor_precio = vec[0].precio
    datos_mayor = to_string(vec[0])

    # recorre el vector
    for i in range(1, len(vec)):
        # compara cada elemento con el mayor registrado
        if vec[i].precio > mayor_precio:
            mayor_precio = vec[i].precio
            datos_mayor = to_string(vec[i])

    return datos_mayor


def buscar_descripcion(vec, descripcion):
    """
    5.	Determinar si existe una prenda cuya descripción sea igual a x,
siendo x un valor que se carga por teclado. Si existe, mostrar sus datos
junto con el importe que representa (stock * precio).
Si no existe, informar con un mensaje.
Si existe más de un registro que coincida con esos parámetros de búsqueda,
debe mostrar todos los que encuentre.
(busqueda multiple o filtro, secuencial)

    """
    vec_descripciones = []

    for i in range(len(vec)):
        if vec[i].descripcion == descripcion:
            vec_descripciones.append(vec[i])

    return vec_descripciones


def buscar_tipo_secuencial(vec, tipo):
    """
    6.	Determinar si existe una prenda cuya tipo de prenda sea igual a x,
siendo x un valor que se carga por teclado. Si existe, mostrar sus datos
Si no existe, informar con un mensaje. Solo muestra el primero que encuentra.
(busqueda unica, secuencial)
    """
    res = None

    for i in range(len(vec)):
        if vec[i].tipo == tipo:
            res = vec[i]
            # obligatorio el break porque es busqueda unica
            break

    return res
