# Registro
class Socios:
    def __init__(self, numero, nombre, tipo, actividad):
        self.numero = numero
        self.nombre = nombre
        self.tipo = tipo
        self.actividad = actividad


def to_string(vector):
    res = 'Identificacion: ' + str(vector.numero) + '\t'
    res += 'Nombre: ' + vector.nombre + '\t'
    res += 'Tipo: ' + vector.tipo + '\t'
    res += 'Actividad: ' + vector.actividad
    return res


def carga_datos(vector, n):
    for i in range(n):
        numero = int(input('Ingrese el numero de socio: '))
        nombre = input('Ingrese el nombre del socio: ')
        tipo = asignacion_tipo()
        actividad = asignacion_actividad()
        print('-' * 50)
        # Se agrega el arreglo al vector de datos.
        parcial = Socios(numero, nombre, tipo, actividad)
        vector.append(parcial)


def asignacion_tipo():
    print('1 - Niño.\n'
          '2 - Joven.\n'
          '3 - Adulto.')
    t = int(input('Ingrese el tipo de socio(1-3): '))
    while t < 1 or t > 3:
        print('Error, el numero debe ser 1, 2 o 3')
        t = int(input('Ingrese el tipo de socio(0-3): '))

    tipo = None
    if t == 1:
        tipo = 'Niño'
    elif t == 2:
        tipo = 'Joven'
    elif t == 3:
        tipo = 'Adulto'
    return tipo


def asignacion_actividad():
    print('1 - Basket.\n'
          '2 - Tenis.\n'
          '3 - Futbol.')
    t = int(input('Ingrese el tipo de actividad(1-3): '))
    while t < 1 or t > 3:
        print('Error, el numero debe ser 1, 2 o 3')
        t = int(input('Ingrese el tipo de actividad(0-3): '))

    tipo = None
    if t == 1:
        tipo = 'Basket'
    elif t == 2:
        tipo = 'Tenis'
    elif t == 3:
        tipo = 'Futbol'
    return tipo


def add_in_order(vec, numero):
    # Inicializar n y pos
    n = len(vec)
    pos = n
    # Recorrer secuencialmente
    for i in range(n):
        if numero < vec[i]:
            pos = i
            break
    # Agrega en la posicion el nuevo numero.
    vec[pos:pos] = [numero]
