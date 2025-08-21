import os.path
import pickle


# Una empresa concesionaria de cabinas de peaje necesita un programa que le permita llevar
# estadísticas de las operatorias de los diferentes cobros realizados en sus puestos de peaje.
# De cada Cobro, se tiene un número identificatorio, el nombre del puesto que hizo el cobro (una
# cadena para describirlo, terminada en punto. Por ejemplo: “Autopista Carlos Paz.”, “Córdoba acceso
# norte.”, etc), el monto cobrado, el domino o patente del auto al que se le cobró (una cadena), y la
# hora en que se le cobró (para simplificar, un número entero entre 0 y 23). En base a lo anterior, realizar
# un programa completo que a través de un menú de opciones y aplicando las validaciones que usted considere
# necesarias, realice los siguientes punto:

class Cobro():
    def __init__(self, num, nom, monto, patente, hora):
        self.num = num
        self.nom = nom
        self.monto = monto
        self.patente = patente
        self.hora = hora


def display(cobro):
    print("el numero identificatorio:", cobro.num, end="  -")
    print("nombre del puesto:", cobro.nom, end="  -")
    print("monto cobrado:", cobro.monto, end="  -")
    print(" patente :", cobro.patente, end="  -")
    print(" hora del cobro:", cobro.hora)


def validate(inf):
    n = int(input("INGRESAR UN NUMERO MAYOR A " + str(inf) + " :"))
    while n < inf:
        n = int(input("ERROR...debe cargar de nuevo:"))
    return n


def validar_entre(inf, sup):
    t = int(input("INGRESAR UN NUMERO ENTRE " + str(inf) + " Y " + str(sup) + " :"))
    while t < inf or t > sup:
        t = int(input("ERROR...cargar de nuevo:"))
    return t


def crear_arreglo(v, n):
    for i in range(n):
        num = int(input("ingresar el numero identificatorio:"))
        nom = input("ingresar el nombre del puesto:")
        monto = float(input("ingresar el monto cobbrado:"))
        patente = input("ingresar la patente:")
        print("INGRESAR LA HORA:")
        hora = validar_entre(0, 23)

        cobro = Cobro(num, nom, monto, patente, hora)

        v.append(cobro)


def mostrar_arreglo(v):
    n = len(v)
    for i in range(n):
        display(v[i])


# 3. Muestre un listado ordenado por número de identificación de los puestos, de menor a mayor, pero que sólo
# contenga los datos de los registros cuyo importe pagado sea menor a un valor m que se pasa como parámetro.

def ordenar(v):
    n = len(v)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if v[i].num > v[j].num:
                v[i], v[j] = v[j], v[i]


def mostrar_ordenado(v, m):
    ordenar(v)
    for i in range(len(v)):
        if v[i].monto < m:
            display(v[i])


# 4. Determine el monto acumulado que se cobró durante cada una de las 24 horas del día en las diferentes
# casillas de peaje (un total de 24 acumuladores). Pero muestre sólo los resultados que sean diferentes de
# 0 y que correspondan a horas nocturnas (horas entre las 20 y las 23, y entre las 0 y las 6).

def acum(v):
    ac = [0] * 24
    for i in range(len(v)):
        ac[v[i].hora] += v[i].monto

    for i in range(24):
        if ac[i] > 0 and 20 <= ac[i] <= 23:
            print("el monto acumulado de la hora ", i, "es :", ac[i])


# 5. Genere un archivo binario con todos los registros de cobros que se hicieron desde un puesto de cobro
# cuyo número de identificación id se pasa como parámetro.
def crear_archivo(v, fd, id):
    m = open(fd, "wb")
    n = len(v)
    for i in range(n):
        if v[i].num == id:
            pickle.dump(v[i], m)
    m.close()
    print("LISTO...archivo crado")
    print()


def mostrar_archivo(fd):
    if not os.path.exists(fd):
        print("EL ARCHIVO NO EXISTE")
    else:
        m = open(fd, "rb")
        t = os.path.getsize(fd)

        while m.tell() < t:
            cob = pickle.load(m)
            display(cob)
        m.close()


# 7. Informar si se le ha cobrado un peaje a un auto cuya patente es un valor p, a una determinada hora h,
# siendo p y h dos valores pasados como parámetro. Si existe ese cobro, retorne el nombre del puesto que hizo
# el cobro, y muéstre ese nombre en pantalla. Si no existiera tal cobro, informar con un mensaje.

def busqueda(v, p, h):
    n = len(v)
    res = None
    for i in range(n):
        if v[i].patente == p and v[i].hora == h:
            res = v[i].nom + "."

    return res


def analisis(res):
    may = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
    tiene_may = False
    cant_palabras = 0
    for car in res:
        if car != " " and car != ".":
            if car in may:
                tiene_may = True
        else:
            if tiene_may:
                cant_palabras += 1
            tiene_may = 0
    print("la cantidad de palabras que contienen una mayuscula son", cant_palabras)
