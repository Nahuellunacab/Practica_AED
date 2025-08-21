import random


class Venta:
    def __init__(self, numero, importe, tipo_fac, apellido, tipo_perf):
        self.numero = numero
        self.importe = importe
        self.tipo_fac = tipo_fac
        self.apellido = apellido
        self.tipo_perf = tipo_perf


def to_string(venta):
    res = ""
    res += "\n numero de factura :" + str(venta.numero)
    res += "  -importe:" + str(venta.importe)
    res += "  -tipo de factura:" + str(venta.tipo_fac)
    res += "  -apellido:" + str(venta.apellido)
    res += "  -tipo de perfume:" + str(venta.tipo_perf)
    return res


def validate(inf):
    t = inf
    while t <= inf:
        t = int(input("ingrese el numero de datos que desee cargar (mayor a " + str(inf) + "):"))
        if t <= inf:
            print("ERROR...cargue de nuevo:")

    return t


# 1- Cargar el arreglo pedido con los datos de n ventas realizadas. Valide que el importe
# de la factura sea mayor a 0 y menor a 200000. Valide que el tipo de factura sea alguno
# de los tipos válidos: A, B, C o E, y valide también que el tipo de perfume sea un número
# entero entre 1 y 17 ambos incluidos. Puede hacer la carga en forma manual, o puede generar
# los datos en forma automática (con valores aleatorios) o puede disponer de ambas técnicas si
# lo desea. Pero al menos una debe programar.

def validar_factura(mensaje):
    n = input(mensaje)
    while n != "A" and n != "B" and n != "C" and n != "E":
        n = input("ERROR...cargue de nuevo")
    return n


def validar_importe(n1, n2):
    n = float(input("cargar el importe:"))
    while n < n1 or n > n2:
        n = float(input("ERROR...cargue de nuevo"))
    return n


def validar_perfume(n1, n2):
    n = int(input("cargar el tipo de perfume:"))
    while n < n1 or n > n2:
        n = int(input("ERROR...cargue de nuevo:"))
    return n


def read(perfumes):
    n = len(perfumes)
    for i in range(n):
        numero = int(input("numero de factura [" + str(i) + "]:"))
        importe = validar_importe(0, 200000)
        tipo_fac = validar_factura("tipo de factura:")
        apellido = input("apellido:")
        tipo_perf = validar_perfume(1, 17)
        perfumes[i] = Venta(numero, importe, tipo_fac, apellido, tipo_perf)


# FUNCION NUEVA !!!
def carga_Automatica(perfumes):
    tipo_factura = ('A', 'B', 'C', 'D')
    ape = ('Lopez', 'Alvarez', 'Rojas', 'Luna')
    n = len(perfumes)
    for i in range(n):
        numero = random.randint(1, 100)
        importe = random.randint(100, 1000)
        factura = random.choice(tipo_factura)
        apellido = random.choice(ape)
        perfume = random.randint(1, 17)
        perfumes[i] = Venta(numero, importe, factura, apellido, perfume)


def mostrar_vector(perfumes):
    n = len(perfumes)
    for i in range(n):
        print(to_string(perfumes[i]))


def ordenar(perfumes):
    n = len(perfumes)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if perfumes[i].apellido < perfumes[j].apellido:
                perfumes[i].apellido, perfumes[j].apellido = perfumes[j].apellido, perfumes[i].apellido


# 2- Mostrar todos los datos de las ventas cuyo importe de factura sea mayor a x y el tipo de
# la factura sea distinto de t (x y t son valores que se cargan por teclado). El listado debe
# salir ordenado de mayor a menor según los apellidos de las personas que realizaron la compra.

def busqueda(perfumes, x, t):
    n = len(perfumes)
    res = None
    for i in range(n):
        if perfumes[i].importe > x and perfumes[i].tipo_fac != t:
            res = perfumes[i]
    return res


# 3- Determinar y mostrar el importe total facturado para cada uno de los 17 tipos posibles
# pero informe por pantalla solamente el total facturado correspondiente al tipo de perfume z
# (cargar el número z por teclado).

def total(perfumes):
    n = len(perfumes)
    vec_conteo = [0] * 17  # 17 contadores
    for i in range(n):
        importe = perfumes[i].importe  # guardar el tipo en esa vuelta
        vec_conteo[i] += importe  # sumar 1 al tipo que se guardo
    return vec_conteo


# FUNCION NUEVA !!!
def importe_Total(perfumes):
    vec = [0] * 17  # vector de conteo
    for i in range(len(perfumes)):
        # Cargamos todos los datos del contador
        # Guardamos el valor del tipo en la variable t para despues poder acceder de forma directa al vector de conteo
        t = perfumes[i].tipo_perf - 1
        # contamos 1
        vec[t] += perfumes[i].importe
    mostrar_Punto3(vec)


# FUNCION NUEVA !!!
def mostrar_Punto3(total):
    zp = validar_Z()
    z = zp - 1  # Se resta uno porque el vector de conteo va desde el cero al 16
    print('Monto total del perfume tipo ', zp,  ' es: ', total[z] ,' $')


# FUNCION NUEVA !!!
def validar_Z():
    z = int(input('Ingrese el tipo de perfume que desee ver el monto total: '))
    while 17 < z < 1:
        print('Error el numero ingresado debe estar comprendido en el rango (1-17)')
        z = int(input('Ingrese el tipo de perfume que desee ver el monto total: '))
    return z


def mostrar(perfumes, tot, z):
    n = len(perfumes)
    for i in range(n):
        if perfumes[i].tipo_perf == z:
            print("el total facturado por el tipo ", z, "es:", tot)


# 4- Mostrar por pantalla el número de factura y el importe, de todas las ventas cuyo tipo de
# perfume se encuentre entre 5 y 12 y que no sean con factura de tipo C. Si no existe ninguna
# venta que cumpla con ese criterio informarlo por pantalla.

def busqueda_tipo(perfumes):
    n = len(perfumes)
    res = []
    for i in range(n):
        if perfumes[i].tipo_perf > 4 and perfumes[i].tipo_perf < 13 and perfumes[i].tipo_fac != "C":
            res.append(perfumes[i])
    return res


def mostrar_f_i(perfumes):
    n = len(perfumes)
    for i in range(n):
        print("numero de factura:", perfumes[i].numero, "   -importe:", perfumes[i].importe)
