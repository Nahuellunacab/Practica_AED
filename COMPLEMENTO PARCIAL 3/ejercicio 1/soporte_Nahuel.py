import random


class Prenda:
    def __init__(self, numero, descripcion, precio, stock, tipo):
        self.identificacion = numero
        self.descripcion = descripcion
        self.precio = precio
        self.stock = stock
        self.tipo = tipo


def mostrarStock(vector):
    res = '- Identificador: ' + str(vector.identificacion)
    res += ' - Descripcion: ' + str(vector.descripcion)
    res += ' - Precio: ' + str(vector.precio) + ' $'
    res += ' - cantidad: ' + str(vector.stock)
    res += ' - tipo: ' + str(vector.tipo)
    return res


def mostrarMenuOpciones():
    print('1- Cargar prendas.\n'
          '2- Mostrar stock de prendas.\n'
          '3- Stock por tipo de prenda.\n'
          '4- Mostrar prenda de mayor precio.\n'
          '5- Busqueda de prenda por descripcion.\n'
          '6- Busqueda por tipo de prenda.\n'
          '7- Salir.\n')


def validacionCantidadElementos():
    n = int(input('Ingrese la cantidad de prendas que deseea cargar: '))
    while n < 1:
        print('Error, el numero debe ser mayor a 0')
        n = int(input('Ingrese la cantidad de prendas que deseea cargar: '))
    return n


def cargaAutomatica(vector, n):
    descrp = ('Camisa   ', 'Remera  ', 'Pulover ', 'Buzo     ', 'Sweater ', 'pantalon', 'jogger  ', 'Medias  ')
    for i in range(n):
        identificador = random.randint(0, 50)
        descripcion = random.choice(descrp)
        precio = round(random.uniform(0, 30000), 2)
        stock = random.randint(0, 1000)
        tipo = random.randint(0, 14)

        vec = Prenda(identificador, descripcion, precio, stock, tipo)
        vector.append(vec)
    return vector


def ordenamientoPorTipo(vec):
    n = len(vec)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if vec[i].tipo > vec[j].tipo:
                vec[i], vec[j] = vec[j], vec[i]
    return vec


def conteoPorTipo(vector):
    conteo = [0] * 15
    for i in range(len(vector)):
        t = vector[i].tipo
        conteo[t] += 1
    return conteo


def muestraConteoPorTipo(vec):
    for i in range(len(vec)):
        if vec[i] > 0:
            print('tipo ' + str(i) + '---> Cantidad de prendas: ' + str(vec[i]))


def busquedaMayorPrecio(v):
    mayor_precio = v[0].precio
    datos_mayor = mostrarStock(v[0])
    for i in range(1, len(v)):
        if v[i].precio > mayor_precio:
            mayor_precio = v[i].precio
            datos_mayor = mostrarStock(v[i])
    return datos_mayor


def busquedaPorDescripcion(v):
    des = input('Ingrese la descripcion que desea buscar: ')
    for i in range(len(v)):
        if des == v[i].descripcion:
            return i
    return - 1
