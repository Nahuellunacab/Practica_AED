# SECUENCIA NUMERICA

n = int(input('ingrese un numero(la carga finaliza con 0):'))

numeros_total = 0
numeros_divisibles_3 = 0
num_anterior = 0
cuadrado_anterior = 0
mayor_impar = 0
numeros_impares = 0
posicion = 0

while n != 0:
    numeros_total += 1
    if n % 3 == 0:
        numeros_divisibles_3 += 1
    if (num_anterior ** 2) == n:
        cuadrado_anterior += 1
    if n % 2 != 0:
        numeros_impares += 1
        if mayor_impar < n:
            mayor_impar = n
            posicion = numeros_total
    num_anterior = n
    n = int(input('ingrese un numero(la carga finaliza con 0):'))

print('cantidad de numeros totales:', numeros_total)
print('cantidad de numeros divisibles por 3:', numeros_divisibles_3)
print('cantidad de numeros que son el cuadrado del anterior:', cuadrado_anterior)
print('cantidad de numeros impares:', numeros_impares)
print('el mayor numero impar es:', mayor_impar)
print('la posicion del numero mayor impar es: numero N°', posicion)
