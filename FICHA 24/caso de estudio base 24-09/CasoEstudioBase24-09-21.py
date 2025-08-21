"""
Luego de las elecciones nacionales, la junta electoral debe procesar 2 archivos con el fin de obtener
los datos del ganador de las elecciones.
El primer archivo se llama votos.dat y contiene un listado de Votos, cada voto contiene los siguientes datos:
candidato (codificado de 0 a 6), provincia (codificada de 0 a 20) y votante.
El segundo archivo Candidatos.dat contiene un listado de Candidatos, cada candidato contiene código y nombre.
Se pide:
1.	Crear todas las estructuras necesarias para resolver los puntos siguientes.
2.	Realizar un menú de opciones para invocar las funciones de los puntos siguientes.
3.	Mostrar el listado completo de los archivos de votos y de candidatos.
4.	Generar y mostrar una matriz, donde cada fila sea una provincia, cada columna sea un candidato y
    sus componentes tengan la cantidad de votos que recibió ese candidato en esa provincia.
5.	Grabar y mostrar un vector con los candidatos, se debe registrar el código, nombre y cantidad de
    votos que recibió, la cantidad de votos la puede obtener sumando los valores de la matriz o recorriendo
    el archivo de votos, el vector debe quedar ordenado por código a medida que se va cargando.
"""

import pickle
import os.path


# definicion de class

class Voto:
    # Definimos constructor o inicilizador del registro
    def __init__(self, candidato, provincia, votante):
        self.candidato = candidato  # Codificado de 0 a 6
        self.provincia = provincia  # Codificado de 0 a 20
        self.votante = votante

    # Arma y retorna una cadena con todos los campos del registro
    def __str__(self):
        res = ''
        res += 'Candidato: ' + str(self.candidato)
        res += '- Provincia: ' + str(self.provincia)
        res += '- Votantes: ' + str(self.votante)
        return res


class Candidato:
    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre

    # Arma y retorna cada uno de los datos del registro
    def __str__(self):
        res = ''
        res += 'Nombre: ' + str(self.nombre)
        res += '- Codigo: ' + str(self.codigo)
        return res


class CandidatoCompleto:
    def __init__(self, nombre, codigo, votos):
        self.nombre = nombre
        self.codigo = codigo
        self.votos = votos

    # Arma y retorna cada uno de los datos del registro
    def __str__(self):
        res = ''
        res += 'Nombre: ' + str(self.nombre)
        res += '- Codigo: ' + str(self.codigo)
        res += '- Cantidad de votos: ' + str(self.votos)
        return res


# Leer el archivo votos.dat y cargarlo en memoria para mostrarlo
def mostrarArchivoVotos(archivos_votos):
    #  Verificar que el archivo votos.dat exista
    if not os.path.exists(archivos_votos):
        print('El archivo no existe...')
    else:
        # Abrir el archivo de votos para leer en forma binaria
        m = open(archivos_votos, 'rb')
        contador = 0
        # Recorrer el archivo
        # leyendo cada registro
        # Y subiendolo a memoria para luego mostrarlo en pantalla
        # Conocer el tamaño del archivo
        t = os.path.getsize(archivos_votos)
        # Tamaño en bytes del archivo
        print('Tamaño del archivo: ', t)

        # Se utiliza el ciclo while para comparar el file pointer con el tamaño del archivo
        # Para saber el tamaño del fill pointer usamos la funcion tell
        while m.tell() < t:
            # Leer el registro
            hola = pickle.load(m)  # pickle serializa en voto (lo pasa en forma de registro)
            contador += 1
            # Invocando al metodo con funcion __str__ creado en la clase Voto
            print(hola)
        print('Cantidad de votos: ', contador)
        # Cerrar el archivo
        m.close()


def mostrarArchivoCandidatos(archivos_candidatos):
    #  Verificar que el archivo candidatos.dat exista
    if not os.path.exists(archivos_candidatos):
        print('El archivo no existe...')
    else:
        # Abrir el archivo de votos para leer en forma binaria
        m = open(archivos_candidatos, 'rb')
        contador = 0
        # Recorrer el archivo
        # leyendo cada registro
        # Y subiendolo a memoria para luego mostrarlo en pantalla
        # Conocer el tamaño del archivo
        t = os.path.getsize(archivos_candidatos)
        # Tamaño en bytes del archivo
        print('Tamaño del archivo: ', t)

        # Se utiliza el ciclo while para comparar el file pointer con el tamaño del archivo
        # Para saber el tamaño del fill pointer usamos la funcion tell
        while m.tell() < t:
            # Leer el registro
            candidatos = pickle.load(m)  # pickle serializa en voto (lo pasa en forma de registro)
            contador += 1
            # Invocando al metodo con funcion __str__ creado en la clase Voto
            print(candidatos)
        print('Cantidad de candidatos: ', contador)
        # Cerrar el archivo
        m.close()


def generarMatriz(archivo_votos):
    # Provincias de 0 a 20, osea 21 filas
    # Candidatos de 0..6, osea 7 columnas
    # Contenido de la matriz: cantidad de votos por provincia y candidato.
    # Generar una matriz de conteo(destino final).
    # Los datos se sacan del archivo votos.dat (Origen).

    # Generar la matriz
    # Primero determinar que valores se inicializan
    # Luego crear el vector de columnas
    # Iterar con un ciclo for con el total de filas.
    mat = [[0] * 7 for _ in range(21)]  # 21x7
    # Verificar que el archivo votos.dat exista
    if not os.path.exists(archivo_votos):
        print('El archivo no existe')
    else:
        m = open(archivo_votos, 'rb')
        t = os.path.getsize(archivo_votos)

        # Recorrer el archivo
        while m.tell() < t:
            # Leer registro
            voto = pickle.load(m)
            # # Grabar la matriz en la posicion que corresponda
            # Ver la posicion de los indices
            fila = voto.provincia  # 0...20
            columna = voto.candidato  # 0...6
            # Asignar en la matriz en las posiciones encontradas el conteo de votos
            mat[fila][columna] += 1
        # Cuando termine el recorrido
        # Cerrar el archivo
        m.close()
    mostrarMatriz(mat)


def mostrarMatriz(mat):
    # Mostrar a matriz
    print('Los datos de la matriz son: ')
    # Recorrer la matriz mostrando los datos
    for i in range(len(mat)):
        for j in range(len(mat[i])):
            print('Provincia: ', str(i), 'Candidato: ', str(j), ':', mat[i][j])


def vectorCandidato(archivo_votos, archivo_candidatos):
    # corroborar que los archivos existan.
    if not os.path.exists(archivo_votos) and os.path.exists(archivo_candidatos):
        print('Hay un archivo que no existe')
    else:
        pass



def test():
    archivo_votos = 'votos.dat'
    archivo_candidatos = 'candidatos.dat'
    op = -1
    while op != 5:
        print('-' * 100)
        print('1. Mostrar los votos : ')
        print('2. Mostrar los candidatos : ')
        print('3. Mostrar la matriz :')
        print('4. Generar y mostrar el vector')
        print('5. Salir')
        op = int(input('\nIngrese número de opción: '))
        print()

        if op == 1:
            mostrarArchivoVotos(archivo_votos)
        elif op == 2:
            mostrarArchivoCandidatos(archivo_candidatos)
        elif op == 3:
            generarMatriz(archivo_votos)

        elif op == 4:
            pass
        elif op == 5:
            print('-------Fin del programa-------')


if __name__ == '__main__':
    test()
