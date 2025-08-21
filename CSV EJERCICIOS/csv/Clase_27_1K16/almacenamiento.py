import os.path

import registro_canciones


def cargar_datos(nombre_archivo):
    """
    Cargar los datos contenidos en el archivo
    cuyo nombre viene por parámetros
    :param nombre_archivo: El nombre del archivo donde debemos leer
    :return: Arreglo de registros con canciones en el ranking
    """
    v = None
    if os.path.exists(nombre_archivo):
        # Procesar
        v = []
        # Abrir el archivo
        archivo = open(nombre_archivo, 'rt')

        contador = 0
        # Iterar línea por línea
        for linea in archivo:
            contador += 1

            if contador == 1:
                continue

            # Eliminamos el \n del final
            if linea[-1] == '\n':
                linea = linea[:-1]

            # Alternativa 'Dificil'
            # campos = separar_campos(linea)
            # Alternativa fácil
            campos = linea.split(',')

            # Creamos la canción
            c = registro_canciones.Cancion(
                int(campos[0]),  # Puesto
                campos[1],  # Artista
                campos[2],  # Tema
            )
            v.append(c)

        # Cerrar el archivo
        archivo.close()

    else:
        print('El archivo no existe!')

    return v


def separar_campos(linea, separador=','):
    """
    Toma UNA línea de texto y la separa en sus
    campos de acuerdo al separador
    :param linea: El texto a procesar
    :param separador: El separador a considerar
    :return: Un arreglo con un elemento por campo.
    Por ejemplo: Si línea -> "22,Olivia Rodrigo,Good 4 U"
    el resultado es ["22", "Olivia Rodrigo", "Good 4 U"]
    """
    campos = []
    cadena = ''
    for car in linea:
        if car == separador:
            campos.append(cadena)
            cadena = ''
        else:
            cadena += car

    if cadena != '':
        campos.append(cadena)

    return campos


def guardar_datos(nombre_archivo, v):
    """
    Guarda todos los registros del tipo Canción
    que hay en v en un archivo .csv separado por coma
    :param nombre_archivo: El archivo a crear
    :param v: Los datos a guardar
    :return: None
    """
    # Abrir el archivo
    m = open(nombre_archivo, 'wt')

    # Grabo la cabecera
    m.write('#Puesto,Artista,Tema\n')
    # Recorrer los registros a grabar
    for cancion in v:
        # Convertir el registro (la canción)
        # En una línea de texto, separada por comas
        linea = '{},{},{}\n'\
            .format(cancion.puesto, cancion.artista, cancion.nombre)
        # Guardamos la línea
        m.write(linea)

    # Cerrar el archivo
    m.close()

def prueba():
    campos = separar_campos('22,Olivia Rodrigo,Good 4 U')
    for campo in campos:
        print(campo)


if __name__ == '__main__':
    prueba()
