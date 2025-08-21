import math
import os.path
import pickle


class Point:
    def __init__(self, cx, cy, desc='p'):
        self.x = cx
        self.y = cy
        self.descripcion = desc


def to_string(point):
    r = str(point.descripcion) + '(' + str(point.x) + ', ' + str(point.y) + ')'
    return r


def carga_Arreglo(archivo, puntos):
    fd = archivo
    t = os.path.getsize(fd)
    m = open(fd, 'rb')
    while m.tell() < t:
        points = pickle.load(m)
        puntos.append(points)
    m.close()


def distance_between(p1, p2):
    # calcular "delta y" y "delta x"
    dy = p2.y - p1.y
    dx = p2.x - p1.x

    # Distancia entre ellos... Pitágoras...
    return math.sqrt(pow(dx, 2) + pow(dy, 2))


def principal():
    puntos = []
    fd = 'puntos.df4'
    carga_Arreglo(fd, puntos)
    print('Tamaño del arreglo de puntos:', len(puntos))
    dmax = 0
    dmin = distance_between(puntos[0], puntos[1])
    n = len(puntos)
    for i in range(0, n - 1):
        for j in range(i + 1, n):
            d = distance_between(puntos[i], puntos[j])
            if d < dmin:
                dmin = d
            if d > dmax:
                dmax = d

    print('La distancia minima es: ', round(dmin))
    print('La distancia maxima es: ', round(dmax))


if __name__ == '__main__':
    principal()
