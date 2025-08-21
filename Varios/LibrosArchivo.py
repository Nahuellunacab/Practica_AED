import random
import pickle
import os
import os.path

__author__ = 'Catedra de AED'


class Libro:
    def __init__(self, cod, tit, aut, cant):
        self.codigo = cod
        self.titulo = tit
        self.autor = aut
        self.stock = cant

def to_string(libro):
    return ('Codigo:' + str(libro.codigo) + ' - Titulo:' + libro.titulo + ' - Autor:' +
            libro.autor +' - Stock:' + str(libro.stock))


def cargar_archivo(fd):
    n = int(input('Cuantos libros desea cargar?: '))
    m = open(fd, 'wb')

    for i in range(n):
        #genera los datos
        cod = random.randint(1, 10000)
        tit = 'Titulo ' + str(i)
        aut = 'Autor ' + str(i)
        cant = random.randint(0, 100)
        #crea el registo
        lib = Libro(cod, tit, aut, cant)
        #graba en el archivo
        pickle.dump(lib, m)
    m.close()


def mostrar_archivo(fd):
    if not os.path.exists(fd):
        print('El archivo', fd, 'no existe...')
    else:
        print('Contenido actual del achivo', fd, ':')
        m = open(fd, 'rb')

        t = os.path.getsize(fd)
        while m.tell() < t:
            lib = pickle.load(m)
            print(to_string(lib))

        m.close()


def test():
    fd = 'libros.dat'

    cargar_archivo(fd)
    mostrar_archivo(fd)


test()
