# Mayor numero en orden par

n = int(input('ingrese un numero(termina con 0):'))
numeros_en_total = 0
numero_par = 0
numero_impar = 0
par_mayor = 0

while n != 0:
    div = n % 2
    print('resto de division:', div)
    numeros_en_total += 1
    if div == 0:
        numero_par += 1
        if n > par_mayor:
            par_mayor = n
    elif div != 0:
        numero_impar += 1

    n = int(input('ingrese un numero(termina con 0):'))

print('cantidad de numeros pares:', numero_par)
print('cantidad de numeros impares:', numero_impar)
print('cantidad de numeros totales ingresados:', numeros_en_total)
print('el mayor numero par ingresado es:', par_mayor)
