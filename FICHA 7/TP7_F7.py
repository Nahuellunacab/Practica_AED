# NUMEROS: MAYOR Y MENOR

numero_par_mayor = -999999999999999999999999999999999999999999
numero_impar_menor = 99999999999999999999999999999999999999999

n = int(input('ingrese cuantos numeros quiere cargar:'))

for i in range(n):
    numeros = int(input('ingrese un numero positivo o negativo:'))
    if numeros % 2 == 0:
        if numeros > numero_par_mayor:
            numero_par_mayor = numeros
    elif numeros % 2 != 0:
        if numeros < numero_impar_menor:
            numero_impar_menor = numeros

print('numero par mayor es:', numero_par_mayor)
print('numero impar menor es:', numero_impar_menor)
