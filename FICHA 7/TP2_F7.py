# 2. Secuencia de impares
# Cargar por teclado dos números, e imprimir los números impares que se encuentran comprendidos entre ellos
# en forma ascendente y descendente.


numero_1 = int(input('ingrese el primero numero: '))
numero_2 = int(input('ingrese el segundo numero: '))

for i in range(numero_1, numero_2 + 1, 1):
    if i % 2 != 0:
        print(i, end='-')
print('\n')
print('-'*80)
for i in range(numero_2, numero_1, -1):
    if i % 2 != 0:
        print(i, end='-')
