"""
                                    2. CABAÑAS
Una empresa dedicada al alquiler de cabañas de veraneo desea almacenar la información referida
a los n alquileres de la temporada estival en un arreglo de registros (cargar n por teclado).

Por cada alquiler, se pide guardar el DNI de la persona que hizo la reserva, monto del alquiler
y un código entre 0 y 9 que indica el tipo de cabaña alquilada.

Se pide desarrollar un programa en Python que permita:

    - Cargar el arreglo pedido (validar tipo de cabaña).
    - Trasladar a un archivo los alquileres que registraron un monto mayor a x, siendo x un valor pasado por parámetro.
    - Usando los datos del archivo, determinar y mostrar el monto total recaudado por cada tipo de cabaña posible.
"""


def


def carga_Archivo(datos):
    m = open('cabañas.txt', 'w')
    m.write(to_String(datos))
    m.close()


def to_String(vector):
    r = 'DNI: ' + vector.dni
    r += 'Monto: ' + str(vector.monto)
    r += 'Tipo: ' + str(vector.codigo)
    return r


def validacion():
    c = int(input('Ingrese el codigo de la cabaña(0-9):'))
    while c < 0 or c > 9:
        print('ERROR, El codigo esta fuera del intervalo valido, ingrese nuevamente.')
        c = int(input('Ingrese el codigo de la cabaña(0-9):'))
    return c


# Constructor del arreglo
class Datos:
    def __init__(self, dni, monto, codigo):
        self.dni = dni
        self.monto = monto
        self.codigo = codigo


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\tALQUILER DE CABAÑAS\n')
    totales = []
    eleccion = 0
    while eleccion != 4:
        print('~' * 100)
        print('1 - Cargar datos.\n'
              '2 - Registrar archivos de un monto mayor a x.\n'
              '3 - Monto total recaudado.\n'
              '4 - SALIR.\n')
        eleccion = int(input('Ingrese la opcion que desee: '))
        if eleccion == 4:
            break
        elif eleccion == 1:
            n = int(input('Ingrese la cantidad de alquileres que desee registrar: '))
            for i in range(n):
                print('~' * 50)
                print('Ingrese los datos de la cabaña N°' + str(i + 1))
                dni = input('Ingrese el DNI: ')
                monto = int(input('Ingrese el monto: '))
                codigo = validacion()
                parcial = Datos(dni, monto, codigo)
                totales.append(parcial)
        elif eleccion == 2:
            if len(totales) != 0:
                m = int(input('Ingrese el monto de referencia: '))
                for i in range(len(totales)):
                    if totales[i].monto >= m:
                        carga_Archivo(totales[i])




            else:
                print('Todavia no hay datos cargados en el registro')
        elif eleccion == 3:
            if len(totales) != 0:
                pass
            else:
                print('Todavia no hay datos cargados en el registro')
        else:
            print('El numero que ingreso no pertenece a ninguna opcion por favor ingrese su opcion nuevamente.')


if __name__ == '__main__':
    principal()
