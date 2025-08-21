"""
Un colegio o asociación de profesionales mantiene información sobre sus distintos miembros. Por cada miembro se
registran los campos siguientes: número de dni del profesional (un número entero), nombre del profesional (una
cadena), importe que paga al colegio por mes, tipo de afiliación (un valor entre 0 y 4 incluidos, por ejemplo de la forma
0: vitalicio, 1: transitorio, 2: indirecto, etc.) y un número que identifica el tipo de trabajo que desempeña (un número
entero entre 0 y 14 incluidos, para indicar (por ejemplo): 0: empleado, 1: jefe o director, 2: administrativo, etc.) Se pide
definir un tipo registro Profesional con los campos que se indicaron, y un programa completo con menú de opciones
para hacer lo siguiente:
1- Cargar los datos de n registros de tipo Profesional en un arreglo de registros (cargue n por teclado). Puede cargar
    los datos manualmente, o puede generarlos aleatoriamente. El arreglo debe crearse de forma que siempre quede
    ordenado de menor a mayor, según el dni de los profesionales. Se considerará incorrecta la solución basada en
    cargar el arreglo completo y ordenarlo al final.
2- Mostrar el arreglo creado en el punto 1, a razón de un registro por línea.
3- A partir del arreglo, crear un archivo de registros en el cual se copien los datos de todos los profesionales cuyo tipo
    de trabajo sea 3, 4 o 5 y cuyo importe pagado mensual sea mayor a un valor x que se carga por teclado.
4- Mostrar el archivo creado en el punto 3, a razón de un registro por línea en la pantalla.
5- Buscar en el arreglo creado en el punto 1 un registro en el cual el nombre del profesional sea igual a nom (cargar
    nom por teclado). Si existe, mostrar por pantalla todos los datos de ese registro. Si no existe, informar con un
    mensaje. La búsqueda debe detenerse al encontrar el primer registro que coincida con el patrón pedido.
6- Usando el arreglo creado en el punto 1, determine la cantidad de profesionales de cada posible tipo d afiliación por
    cada posible tipo de trabajo (o sea, 5 * 15 = 75 contadores en una matriz de conteo). Muestre sólo los resultados
    que sean diferentes de 0.

"""
import os
import pickle
import random


class Profesional:
    def __init__(self, dni, nombre, importe, tipo, identificacion):
        self.dni = dni
        self.nombre = nombre
        self.importe = importe
        self.tipo = tipo
        self.identificacion = identificacion

    def __str__(self):
        res = ''
        res += 'DNI: ' + str(self.dni)
        res += '- Nombre: ' + str(self.nombre)
        res += '- Importe: ' + str(self.importe)
        res += '- Tipo: ' + str(self.tipo)
        res += '- Identificacion: ' + str(self.identificacion)
        return res


def carga_De_Datos(vec):
    # pedir cuantos datos de usuarios quiere cargar
    nombres = ('juan', 'pedro', 'jose')
    n = int(input('Ingrese el numero de usuarios que desee ingresar: '))

    for i in range(n):
        dni = random.randint(40000000, 50000000)
        nombre = random.choice(nombres)
        importe = random.randint(0, 10000)
        tipo = random.randint(0, 4)
        identificacion = random.randint(0, 14)

        parcial = Profesional(dni, nombre, importe, tipo, identificacion)
        # vec.append(parcial)
        add_in_orderBB(vec, parcial)


def add_in_order(vec, numero):
    # Inicializar n y pos
    n = len(vec)
    pos = n
    # Recorrer secuencialmente
    for i in range(n):
        if numero.dni < vec[i].dni:
            pos = i
            break
    # Agrega en la posicion el nuevo numero.
    vec[pos:pos] = [numero]


def add_in_orderBB(vec, numero):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if int(vec[c].dni) == numero.dni:
            pos = c
            break
        if numero.dni < int(vec[c].dni):
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [numero]


def mostrar_datos(vec):
    for i in range(len(vec)):
        print(vec[i])


def busqueda_Secuencial(vec, nombre):
    for i in range(len(vec)):
        if nombre == vec[i].nombre:
            return i
    return -1


def principal():
    eleccion = 0
    vec = []

    while eleccion != 7:
        print('MENU DE OPCIONES\n'
              '----------------------------\n'
              '1 - Carga de datos.\n'
              '2 - Mostrar el arreglo.\n'
              '3 - Carga de archivos con filtro\n'
              '4 - Mostrar archivo creado.\n'
              '5 - Busqueda por nombre.\n'
              '6 - Matriz.\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        if eleccion == 7:
            break
        elif eleccion == 1:
            """ Cargar los datos de n registros de tipo Profesional en un arreglo de registros (cargue n por teclado). 
                Puede cargar los datos manualmente, o puede generarlos aleatoriamente. El arreglo debe crearse de forma 
                que siempre quede ordenado de menor a mayor, según el dni de los profesionales. Se considerará incorrecta 
                la solución basada en cargar el arreglo completo y ordenarlo al final."""
            carga_De_Datos(vec)

        elif eleccion == 2:
            """Mostrar el arreglo creado en el punto 1, a razón de un registro por línea."""
            mostrar_datos(vec)
        elif eleccion == 3:
            """A partir del arreglo, crear un archivo de registros en el cual se copien los datos de todos los profesionales cuyo tipo
                de trabajo sea 3, 4 o 5 y cuyo importe pagado mensual sea mayor a un valor x que se carga por teclado."""
            # crear vector parcial

            # crear archivo
            m = open('datos_punto3', 'wb')

            x = float(input('Ingrese el importe que desee usar de filtro: '))
            for i in range(len(vec)):
                if vec[i].tipo == 3 or vec[i].tipo == 4 or vec[i].tipo == 5:
                    if int(vec[i].importe) > x:
                        pickle.dump(vec[i], m)
                        print(vec[i])
            print('CARGA FINALIZADA')
            m.close()
        elif eleccion == 4:
            """Mostrar el archivo creado en el punto 3, a razón de un registro por línea en la pantalla."""
            nombre_archivo = 'datos_punto3'
            m = open(nombre_archivo, 'rb')
            t = os.path.getsize(nombre_archivo)
            while m.tell() < t:
                hola = pickle.load(m)
                print(hola)
            m.close()

        elif eleccion == 5:
            """Buscar en el arreglo creado en el punto 1 un registro en el cual el nombre del profesional sea igual a nom (cargar
                nom por teclado). Si existe, mostrar por pantalla todos los datos de ese registro. Si no existe, informar con un
                mensaje. La búsqueda debe detenerse al encontrar el primer registro que coincida con el patrón pedido"""

            nom = input('Ingrese el nombre que desee buscar: ')
            t = busqueda_Secuencial(vec, nom)
            if t >= 0:
                print(vec[t])
            else:
                print('No se han encontrado datos con ese nombre.')
        elif eleccion == 6:
            """Usando el arreglo creado en el punto 1, determine la cantidad de profesionales de cada posible tipo d afiliación por
                cada posible tipo de trabajo (o sea, 5 * 15 = 75 contadores en una matriz de conteo). Muestre sólo los resultados
                que sean diferentes de 0."""
            mat = [[0] * 15 for _ in range(5)]  # 5x15
            for i in range(len(vec)):
                tipo_t = vec[i].identificacion
                tipo = vec[i].tipo
                mat[tipo][tipo_t] += 1
            # Mostrar matriz

            for t in range(len(mat)):
                for j in range(len(mat[t])):
                    if mat[t][j] != 0:
                        print('tipo:usuario: ', str(t), 'tipo_trabajo: ', str(j), '---->', mat[t][j])
        else:
            print('La opcion que ingreso es incorrecta.')


if __name__ == '__main__':
    principal()
