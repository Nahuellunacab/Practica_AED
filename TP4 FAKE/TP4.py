import os.path
import pickle
from registros_tp4 import *


# Pasamos el archivo csv a un registro
def registro_Archivo(archivo, vec):
    # En esta funcion se debe leer el archivo y guardarlo en un registo.
    # Primero comprobamos que el archivo exista.
    if not os.path.exists(archivo):
        print('El archivo, ', archivo, 'No existe')
        return
    else:
        # Abrimos el archivo
        m = open(archivo, 'rt')
        # interar linea por linea
        for linea in m:
            # Eliminamos las comas
            campos = linea.split(',')
            # creamos el registro de paises
            p = Paises(campos[0], campos[1], campos[2], campos[3])

            # Aplicamos la funcion add in order con busqueda binaria
            add_in_order(vec, p)
    m.close()
    return vec


# Se busca y se muestra el pais que mas campeonatos gano
def mas_Campeon(vec):
    mayor_ganador = 0
    datos_ganador = []
    for i in range(len(vec)):
        if int(vec[i].torneos) > mayor_ganador:
            mayor_ganador = int(vec[i].torneos)
            datos_ganador = [vec[i]]
        elif int(vec[i].torneos) == mayor_ganador:
            datos_ganador.append(vec[i])
    print('Paises que mas mundiales ganaron:')
    for i in range(len(datos_ganador)):
        print(datos_ganador[i])


# Se cuenta la cantidad de paises con campeonatos por confederaciones
def conteo_Por_Confederaciones(vec):
    # creamos un vector de conteo
    conteo = [0] * 6
    for i in range(len(vec)):
        if int(vec[i].torneos) != 0:
            conteo[int(vec[i].confederacion)] += 1
    # una vez que se conto , se muestran los resultados.
    print('Lista de cantidad mundiales por confederacion:')
    for i in range(5):
        print(asig_Confederacion(i), ':', conteo[i])


# Se hace el vector con los registros de una confederacion X
def confederacionX(vec, vec_arreglo):
    x = seleccionConfederacion()
    # Se agregan al vector vec_arreglo los registros con los paises de esa confederacion
    for i in range(len(vec)):

        if int(vec[i].confederacion) == x:
            c = Confederacion(vec[i].nombre, vec[i].puntos, vec[i].torneos)
            vec_arreglo.append(c)
    # Ahora hay que ordenar el vector en orden descendente por puntos
    # ordenamiento de seleccion directa:

    n = len(vec_arreglo)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if int(vec_arreglo[i].puntos) < int(vec_arreglo[j].puntos):
                vec_arreglo[i], vec_arreglo[j] = vec_arreglo[j], vec_arreglo[i]

    # Se carga el arreglo con los registros al archivo
    nombre_archivo = 'clasificacion' + str(x) + '.dat'
    # abrimos el archivo binario
    m = open(nombre_archivo, 'wb')
    pickle.dump(vec_arreglo, m)
    m.close()
    print('Nombre del archivo: ', nombre_archivo)
    print('Cantidad de registros cargados: ', n)


# Realizamos la busqueda del archivo ingresado por el usuario
def datos_Confederacion():
    x = seleccionConfederacion()
    nombre_archivo = 'clasificacion' + str(x) + '.dat'
    # Nos fijamos si el archivo esta creado o no
    # Si no esta creado, lo creamos y avisamos a usuario
    if not os.path.exists(nombre_archivo):
        print('El archivo no existe,se procede a crearlo')
        m = open(nombre_archivo, 'wb')
        m.close()
        print('Archivo creado con exito...')
        print('Nombre: ', nombre_archivo)
    # Si esta creado lo mostramos
    else:
        print('El archivo ', nombre_archivo, 'si existe, a continuacion se muestra su contenido:\n')
        m = open(nombre_archivo, 'rb')
        t = os.path.getsize(nombre_archivo)
        while m.tell() < t:
            confederacion = pickle.load(m)
            print(confederacion)
        m.close()


def principal():
    print('\t\t\t\t\t\t\t\t\t\t\t\t\tRANKING MUNDIAL DE LA FIFA')
    eleccion = 0
    paises = 'paises.csv'
    registros = []
    # GUARDAMOS EL ARCHIVO EN UN REGISTRO
    registros = registro_Archivo(paises, registros)
    while eleccion != 8:
        # Menu de opciones.
        print('-' * 140)
        print('MENU DE OPCIONES\n'
              '----------------\n'
              '1 - Mostrar listado completo de paises.\n'
              '2 - Mostrar pais con mayor cantidad de campeonatos ganados.\n'
              '3 - Mostrar paises por confederacion con campeonatos ganados.\n'
              '4 - Crear archivo binario.\n'
              '5 - Ingresar confederacion por teclado.\n'
              '6 - Generar fixture del campeonato.\n'
              '7 - Busqueda en el fixture.\n'
              '8 - SALIR.\n')
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        print('-' * 140)

        # Opcion para que salga del programa sin ejecutar el codigo.
        if eleccion == 8:
            print('FIN DEL PROGRAMA')
            break

        # PUNTO 1
        elif eleccion == 1:
            """Mostrar el listado completo de países, incluyendo el nombre de la 
                confederación según su codificación numérica."""
            # Se muestra el listado de los paises guardados en el vector "registros"
            for i in range(len(registros)):
                print(registros[i])
            print('Cantidad de registros: ', len(registros))
        # PUNTO 2
        elif eleccion == 2:
            """Informar cuál es el país con mayor cantidad de campeonatos ganados. 
                Si fueran varios, informar todos."""
            mas_Campeon(registros)
        # PUNTO 3
        elif eleccion == 3:
            """Determinar, para cada confederación, cuántos países ganaron algún campeonato"""
            conteo_Por_Confederaciones(registros)
        # PUNTO 4
        elif eleccion == 4:
            """Generar un nuevo vector conteniendo los países de una confederación X que se 
            ingresa por teclado. Los registros no deben incluir el campo confederación. 
            Ordenar el vector por puntaje descendente y guardarlo en un archivo binario con 
            nombre “clasificacionX.dat” donde X es el código de confederación. Mostrar un 
            mensaje que indique nombre del archivo y cantidad de registros que contiene"""
            vec_arreglo = []
            confederacionX(registros, vec_arreglo)
        # PUNTO 5
        elif eleccion == 5:
            """ Ingresar una confederación por teclado y buscar su archivo de clasificación 
                (realizado en el ítem anterior). Si no existe, generar su archivo de clasificación. 
                Si existe, mostrar su contenido."""
            datos_Confederacion()
        # PUNTO 6
        elif eleccion == 6:
            pass
        # PUNTO 7
        elif eleccion == 7:
            pass
        # Se avisa que la opcion ingresada no es correcta
        else:
            print('La opcion que ingreso no es correcta, por favor ingrese nuevamente su eleccion.')


if __name__ == '__main__':
    principal()
