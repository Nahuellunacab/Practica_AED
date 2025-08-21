# MENORES Y PROMEDIO
import random

numeros = 0
menor = 100000
menores = 0
men = 0
promedio = 0

while numeros < 5000:
    numeros += 1
    aleatorios = random.randint(0, 100000)
    print(aleatorios)
    if aleatorios < menor:
        menor = aleatorios
    elif aleatorios < 10000:
        men += aleatorios
        menores += 1
        promedio = men // menores

print('la cantidad de numeros generados es:', numeros)
print('el numero menor es:', menor)
print('cantidad de numeros menores a 10000:', menores)
print('sumatoria de numeros menores a diez mil:', men)
print('el promedio es:', promedio)
