def grabar_desde_cero():
    m = open('datos.txt', 'w+')
    print('Archivo reseteado para la carga desde cero...')
    n = input('Ingrese el texto que desee ingresar: ')
    m.write(n)


def grabar_lineas():
    m = open('datos.txt', 'a')
    n = input('Ingrese el texto que desee agregar al archivo: ')

    m.write(n + '\n')

    m.close()


def leer_todo():
    m = open('datos.txt', 'r')
    todo = m.read()
    print('Contenido completo:')
    print(todo)
    m.close()


def principal():
    grabar_lineas()
    leer_todo()
    grabar_desde_cero()
    leer_todo()


if __name__ == '__main__':
    principal()
