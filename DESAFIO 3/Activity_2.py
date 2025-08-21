import soporte
from scipy import stats


def frecuencia(v, x):
    cont = 0
    for i in v:
        if i == x:
            cont += 1
    return cont


def busquedaSecuencial(v, x):
    for i in range(len(v)):
        if x == v[i]:
            return i
    return -1


def casiilasdiferentesdecero(vector):
    cont = 0
    for i in vector:
        if i != 0:
            cont += 1
    return cont


def principal():
    contador_pa = 0
    posicion_mayor = None
    conteo = 0
    c = [0] * 300000
    arreglo = soporte.vector_known_range(300000)
    for i in arreglo:
        c[i] += 1
        if c[6] == 1 and conteo < 1:
            conteo += 1
            posicion_mayor = i
        if i == 197100:
            contador_pa += 1
    print('Casillas diferentes de cero: ', casiilasdiferentesdecero(c))
    num_mayor = max(c)

    print('el valor modal es: ', arreglo[posicion_mayor])
    print('la frecuencia es: ', num_mayor)
    print('xxdd: ', contador_pa)
    print('bsbsabsab:', busquedaSecuencial(arreglo, 76462))

    print('posicion del 515:', busquedaSecuencial(c, num_mayor))
    moda = stats.mode(arreglo)
    print('mosaa:', moda)


if __name__ == '__main__':
    principal()
