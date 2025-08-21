# DECIMAL A HEXADECIMAL
import random
n = int(input('numeros que quiere generar:'))

for i in range(n):
    numeros = random.randint(5000, 450000)
    conversion = hex(numeros)
    print(numeros,'/', conversion)
