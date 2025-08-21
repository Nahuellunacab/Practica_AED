# SECUENCIA NUMERICA 2

n = int(input('ingrese un numero, la secuencia finaliza 0:'))

multiplos_de_6 = 0
total_numeros = 0
numero_anterior = 0
numero_anterior2 = 0
divisor_anterior = 0
veces_generada_secuencia = 0

while n != 0:
    total_numeros += 1
    if n % 6 == 0:
        multiplos_de_6 += 1
    if numero_anterior % n == 0 and numero_anterior != 0:
        divisor_anterior += 1
    if n % 2 != 0:
        if numero_anterior == n - 2:
            if numero_anterior == numero_anterior2 + 2 and n == numero_anterior + 2:
                veces_generada_secuencia += 1
    numero_anterior2 = numero_anterior
    numero_anterior = n
    n = int(input('ingrese un numero, la secuencia finaliza 0:'))
promedio_multiplos_6 = (100 * multiplos_de_6) / total_numeros

print('promedio de numeros que son multiplos de 6:', promedio_multiplos_6, '%')
print('cantidad de numeros que son divisor exacto del numero anterior:', divisor_anterior)
print('cantidad de veces que se genero una secuencia de 3 numeros impares o mas:', veces_generada_secuencia)
