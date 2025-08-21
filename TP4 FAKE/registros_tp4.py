class Paises:
    def __init__(self, confederacion, nombre, puntos, torneos):
        self.confederacion = confederacion
        self.nombre = nombre
        self.puntos = puntos
        self.torneos = torneos

    # Hacemos la funcion para la lectura del registro.
    def __str__(self):
        res = ''
        res += 'Confederacion: ' + str(asig_Confederacion(int(self.confederacion)))
        res += '\t- Nombre: ' + str(self.nombre)
        res += '\t- Puntos: ' + str(self.puntos)
        res += '\t- Torneos ganados: ' + str(self.torneos)
        return res


def asig_Confederacion(number):
    res = None
    if number == 0:
        res = 'UEFA'
    elif number == 1:
        res = 'CONMEBOL'
    elif number == 2:
        res = 'CONCACAF'
    elif number == 3:
        res = 'CAF'
    elif number == 4:
        res = 'AFC'
    elif number == 5:
        res = 'OFC'
    return res


class Confederacion:
    def __init__(self, nombre, puntos, torneos):
        self.nombre = nombre
        self.puntos = puntos
        self.torneos = torneos

    # Hacemos la funcion para la lectura del registro
    def __str__(self):
        dat = ''
        dat += '\t- Nombre: ' + str(self.nombre)
        dat += '\t- Puntos: ' + str(self.puntos)
        dat += '\t- Torneos ganados: ' + str(self.torneos)
        return dat


def seleccionConfederacion():
    print('0 - UEFA\t'
          '1 - CONMEBOL\t'
          '2 - CONCACAF\t'
          '3 - CAF\t'
          '4 - AFC\t'
          '5 - OFC\n')
    x = int(input('Ingrese el numero de confederacion que desee elegir: '))
    while x > 5 or x < 0:
        print('0 - UEFA\t'
              '1 - CONMEBOL\t'
              '2 - CONCACAF\t'
              '3 - CAF\t'
              '4 - AFC\t'
              '5 - OFC\n')
        x = int(input('Ingrese el numero de confederacion que desee elegir: '))
    return x


def add_in_order(vector, registro):
    n = len(vector)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if int(vector[c].puntos) == int(registro.puntos):
            pos = c
            break
        if int(registro.puntos) > int(vector[c].puntos):
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vector[pos:pos] = [registro]
