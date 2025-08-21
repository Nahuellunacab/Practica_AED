class Servicio:
    def __init__(self, num, desc, ts, imp, cant):
        self.numero = num
        self.nombre = desc
        self.tipo = ts
        self.importe = imp
        self.cantidad = cant


def to_string(serv):
    r = ''
    r += '{:<15}'.format('Número: ' + str(serv.numero))
    r += '{:<25}'.format('Nombre: ' + serv.nombre)
    r += '{:<15}'.format('Tipo: ' + str(serv.tipo))
    r += '{:<25}'.format('Importe: ' + str(serv.importe))
    r += '{:<15}'.format('Empleados: ' + str(serv.cantidad))
    return r


def write(serv):
    print("Número:", serv.numero, end=' ')
    print("Nombre:", serv.nombre, end=' ')
    print("Tipo:", serv.tipo, end=' ')
    print("Importe:", serv.importe, end=' ')
    print("Empleados:", serv.cantidad)

