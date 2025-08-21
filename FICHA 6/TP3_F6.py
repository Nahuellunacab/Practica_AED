# PROMEDIO DE NUMEROS ALEATORIOS
import random

cantidad_numeros = 0
cantidad_promedios = 0

while cantidad_numeros < 1000:
    cantidad_numeros += 1
    cantidad_promedios += 1
    aleatorio1 = random.randint(1, 100000)
    aleatorio2 = random.randint(1, 100000)
    calculo = (aleatorio1 + aleatorio2) / 2
    print('numero 1:', aleatorio1, '\nnumero 2:', aleatorio2)
    print('el promedio es:', calculo)
    print('-' * 100)
print('cantidad de numeros promediados:', cantidad_promedios)
