# BUSQUEDA DE MAYOR
import random

numeros = 0
mayor = 0

while numeros < 10000:
    numeros += 1
    aleatorios = random.randint(1, 100000)
    print(aleatorios)
    if aleatorios > mayor:
        mayor = aleatorios

print('cantidad de numeros generados:', numeros)
print(' el numero mayor es:', mayor)
