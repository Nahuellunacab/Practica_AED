"""Una empresa dedicada a la venta de lineas para celulares nos pidio un programa que permita realizar una serie de
informes. De cada linea se sabe numero, titular, tipo de producto (valor de 0 a 19), cantidad de minutos consumidos,
provincia donde se activo la linea (valor de 1 a 23).
Usted debe realizar dicho programa, controlado por un menu de opciones para que lleve a cabo los siguientes items:
1 - Cargar un vector un n Lineas, validando que el tamaño a cargar sea mayor a cero y que el tipo de producto y tipo de plan sean
    válidos. El Arreglo debe generarse en forma ordenada por numero.
2 - Listar todas las lineas a razon de un registro por linea.
3 - Generar un archivo binario con todas las lineas donde la cantidad de minutos consumidos superen un valor X ingresado por teclado.
    Muestre dicho archivo a razon de una registro a la vez y al final indique que porcentaje representan las lineas del plan Y ingresado por
    parametro sobre el total de lineas del archivo.
4 - Determinar e informar la cantidad de minutos consumidos por cada tipo de plan y en cada provincia a la que pertenece esa linea
    Son 460 contadores.
5 - Mostrar la linea con menor cantidad de minutos consumidos para las provincias x o y (donde ambos valores son ingresados por
    paramentro), en caso que haya mas de una mostrarlas a todas.
6 - Buscar una linea X ingresada por teclado, para un tipo de producto Y tambien ingresado por teclado. Incrementar sus minutos
    consumidos en un 20% y mostrar los datos de la linea. Caso contrario indicar con un mensaje que no existe."""

# Se construye el arreglo.
import os
import pickle
import random


class Linea:
    def __init__(self, numero, titular, tipo, minutos, provincia):
        self.numero = numero
        self.titular = titular
        self.tipo = tipo
        self.minutos = minutos
        self.provincia = provincia

    # Se imprime el arreglo.
    def __str__(self):
        res = ''
        res += 'Numero: ' + str(self.numero)
        res += ' - Titular: ' + str(self.titular)
        res += ' - Tipo: ' + str(self.tipo)
        res += ' - Minutos: ' + str(self.minutos)
        res += ' - Provincia: ' + str(self.provincia)
        return res


def cargar_datos(vec):
    apellidos = ('Luna', 'Romero', 'Lopez', 'Rodriguez', 'Cordoba')
    n = validacion_carga()
    for i in range(n):
        numero = 3510000000 + random.randint(0, 9000000)
        titular = random.choice(apellidos)
        tipo = random.randint(0, 19)
        minutos = random.randint(10, 1000)
        provincia = random.randint(1, 23)

        parcial = Linea(numero, titular, tipo, minutos, provincia)

        add_in_orderBB(vec, parcial)


def add_in_orderBB(vec, numero):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c].numero == numero.numero:
            pos = c
            break
        if numero.numero < vec[c].numero:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [numero]


def validacion_carga():
    n = int(input('Ingrese la cantidad de lineas que deseea cargar en el registro: '))
    while n <= 0:
        print('ERROR el numero debe ser mayor a cero.')
        n = int(input('Ingrese la cantidad de lineas que deseea cargar en el registro: '))
    return n


def mostrar_lineas(vec):
    print('-' * 140)
    for i in range(len(vec)):
        print(vec[i])
        print('-' * 140)


def carga_archivo_Binario(vec):
    nombre_archivo = 'minutos_mayores'
    x = int(input('Ingrese los minutos minimos: '))
    m = open(nombre_archivo, 'wb')
    for i in range(len(vec)):
        if vec[i].minutos > x:
            pickle.dump(vec[i], m)
    m.close()
    mostrar_archivo(nombre_archivo)


def mostrar_archivo(nombre_archivo):
    t = os.path.getsize(nombre_archivo)
    m = open(nombre_archivo, 'rb')
    while m.tell() < t:
        hola = pickle.load(m)
        print(hola)
    m.close()


def generar_matriz(vec):
    mat = [[0] * 20 for _ in range(24)]
    for i in range(len(vec)):
        tipo_t = vec[i].tipo
        tipo = vec[i].provincia

        mat[tipo][tipo_t] += 1

    for t in range(len(mat)):
        for j in range(len(mat[t])):
            if mat[t][j] != 0:
                print("Provincia: ", str(t), "Tipo de producto: ", str(j), "----->", mat[t][j])


def busqueda_por_minutos(vec):
    x = validacion_Provincia()
    y = validacion_Provincia()
    menor_x = 9999999999999999999
    menor_y = 9999999999999999999
    datos_x = []
    datos_y = []
    for i in range(len(vec)):
        if vec[i].provincia == x:
            if vec[i].minutos < menor_x:
                menor_x = vec[i].minutos
                datos_x = [vec[i]]
            elif vec[i].minutos == menor_x:
                datos_x.append(vec[i])
        elif vec[i].provincia == y:
            if vec[i].minutos < menor_y:
                menor_y = vec[i].minutos
                datos_y = [vec[i]]
            elif vec[i].minutos == menor_y:
                datos_y.append(vec[i])
    print('_' * 100)
    # Mostramos los datos de los menores
    if len(datos_x) != 0:
        print('Lineas con menos minutos de la provincia ' + str(x) + ':')
        for i in range(len(datos_x)):
            print(datos_x[i])
    else:
        print('No hay lineas cargadas en la provincia ' + str(x))
    if len(datos_y) != 0:
        print('Lineas con menos minutos de la provincia ' + str(y) + ':')
        for i in range(len(datos_y)):
            print(datos_y[i])
    else:
        print('No hay lineas cargadas en la provincia ' + str(y))


def validacion_Provincia():
    prov = int(input('Ingrese la provincia que desee buscar: '))
    while 23 < prov < 1:
        prov = int(input('Ingrese la provincia que desee buscar: '))
    return prov


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\t\t\tEMPRESA DE CELULARES')
    eleccion = 0
    vec = []
    while eleccion != 7:
        print('~' * 140)
        print('MENU DE OPCIONES:\n'
              '----------------------------\n'
              '1 - Cargar lineas.\n'
              '2 - Mostrar Lineas.\n'
              '3 - Generar y mostrar el archivo.\n'
              '4 - Matriz de conteo.\n'
              '5 - Busqueda por minutos.\n'
              '6 - \n'
              '7 - SALIR\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('~' * 140)
        if eleccion == 7:
            print('FIN DEL PROGRAMA')
            break

        elif eleccion == 1:
            cargar_datos(vec)
        elif eleccion == 2:
            if len(vec) != 0:
                mostrar_lineas(vec)
            else:
                print('Todavia no hay datos cargados en el vector de registros.')
        elif eleccion == 3:
            if len(vec) != 0:
                carga_archivo_Binario(vec)
            else:
                print('Todavia no hay datos cargados en el vector de registros.')
        elif eleccion == 4:
            if len(vec) != 0:
                generar_matriz(vec)
            else:
                print('Todavia no hay datos cargados en el vector de registros.')
        elif eleccion == 5:
            if len(vec) != 0:
                busqueda_por_minutos(vec)
            else:
                print('Todavia no hay datos cargados en el vector de registros.')
        elif eleccion == 6:
            if len(vec) != 0:
                pass
            else:
                print('Todavia no hay datos cargados en el vector de registros.')
        else:
            print('La opcion que eligio no es correcta, por favor ingrese nuevamente su eleccion.')


if __name__ == '__main__':
    principal()
