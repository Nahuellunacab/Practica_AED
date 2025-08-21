"""
                                10. COMIDAS RAPIDAS
Una casa de Comidas Rápidas realizó una competencia de venta de sus 4 menúes durante una semana.
Se registraron la cantidad de menúes vendidos por tipo y por día y cuánto se recaudó en cada caso
dado que el precio puede variar por distintas promociones que se ofrecen.

Nos piden desarrollar un programa que permita realizar lo siguiente:

Cargar en una matriz los datos de las ventas de cada menú por cada día (cantidad vendida y total
recaudado en cada caso) en la que las filas representan cada uno de los cuatro menúes y cada
columna representa un día de la semana.

    - Determinar el total recaudado por día de la semana entre todos los menúes vendidos (son 7 totales).
    - Determinar la cantidad vendida de cada menú entre todos los días de la semana (son 4 totales).
    - Determinar el menú más vendido.
"""
import random


def principal():
    comidas = ('Ensaladas', 'Hamburguesas', 'Cafe', 'Tostados')
    # Creacion de la matriz...
    matriz = [None] * 4

    for i in range(4):
        # Se crean las columnas para cada fila.
        matriz[i] = [None] * 8
        matriz[i][0] = random.choice(comidas)
        print(matriz[i])


if __name__ == '__main__':
    principal()
