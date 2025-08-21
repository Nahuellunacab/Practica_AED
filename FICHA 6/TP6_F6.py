# NUMEROS PARES E IMPARES

number = int(input('ingrese un numero ( el proceso finaliza con un numero negativo):'))

conteo = 0
punto_a = 0

pares = 0
impares = 0
numeros_0 = 0
while number >= 0:
    conteo += 1
    par = number % 2
    if 50 <= number <= 100:
        punto_a += number
    if par == 0:
        pares += 1
    else:
        impares += 1
    if number == 0:
        numeros_0 += 1
    number = int(input('ingrese un numero ( el proceso finaliza con un numero negativo):'))
if pares == conteo:
    print('todos los numeros fueron pares ')
elif impares == conteo:
    print('todos los numeros fueron impares')


print('numeros ingresados:', conteo)
print('sumatoria de numeros comprendidos entre 50 y 100:', punto_a)
print('cantidad de valores pares ingresados:', pares)
print('cantidad de valores impares ingresados:', impares)
print('cantidad de 0 ingresados:', numeros_0)
