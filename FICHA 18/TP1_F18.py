"""
                                    TRIATLON
El Comité Argentino de Atletismo llevo a cabo una prueba atletica de Triatlón, nos solicito
un programa que valide lo anotado por los jueces del evento, para dicho propósito se deben
cargar los datos de los tres atletas con mejor promedio. De cada atleta se conocen Nombre,
Tiempo Natacion, Tiempo Ciclismo, Tiempo Corriendo (todo en minutos para simplificar los calculos).

Usted debe:

    - Informar tiempo promedio de cada competidor
    - Determinar el podio, indicando el nombre del primer, segundo y tercer mejor promedio
"""


class Atleta:
    def __init__(self, nombre, ciclismo, natacion, running):
        self.nombre = nombre
        self.ciclismo = ciclismo
        self.natacion = natacion
        self.running = running


def registro():
    a = Atleta(
        input('Ingrese el nombre del atleta: '),
        float(input('Ingrese el tiempo de ciclismo: ')),
        float(input('Ingrese el tiempo de natacion: ')),
        float(input('Ingrese el tiempo de running: '))
    )
    return a


def test():
    print('Atleta 1')
    atleta1 = registro()
    print('Atleta 2')
    atleta2 = registro()
    print('Atleta 3')
    atleta3 = registro()

    print(atleta1.nombre, atleta2.nombre, atleta3.nombre)



if __name__ == '__main__':
    test()
