"""
                                USUARIOS(SIN REPETIR !)
Desarrollar un programa que permita gestionar la creación de n nuevos usuarios
de un sistema (n se ingresa por teclado).

Se deben cargar los nombres de usuario uno a uno y guardarlos en un vector.
El programa no debe permitir que se ingrese un nombre repetido.
"""


def busquedaX(vector, x):
    for i in range(len(vector)):
        if x == vector[i]:
            return True
    return False


def validacionN(N):
    while N <= 0:
        print('Error el numero debe ser mayor a 0 !!!')
        N = int(input('Ingrese la cantidad de usuarios que desee ingresar: '))
    return N


def test():
    n = int(input('Ingrese la cantidad de usuarios que desee ingresar: '))
    n = validacionN(n)
    usuarios = []

    for i in range(n):
        datos = input('Ingrese el nombre de un usuario: ')
        existencia = busquedaX(usuarios, datos)
        while existencia:
            print('ERROR ESE NOMBRE YA ESTA CARGADO, PORFAVOR INGRESE UN NOMBRE QUE NO HAYA SIDO CARGADO.')
            datos = input('Ingrese el nombre de un usuario: ')
            # Utilizo la busqueda secuencial para ver si exixte el usuario ya cargado:
            existencia = busquedaX(usuarios, datos)
        usuarios.append(datos)

    print('--->Lista de usuarios ingresados:', usuarios)


if __name__ == '__main__':
    test()
