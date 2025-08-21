# SECUENCIA DE n NUMEROS

n = input('ingrese un numero, muestra los resultados con 0:')

ultimo_numero = 0
numeros_terminados_5 = 0
bandera = 'true'
while n != '0':
    for i in n:
        if ultimo_numero == '5':
            numeros_terminados_5 += 1
        ultimo_numero = i
    n = input('ingrese un numero, muestra los resultados con 0:')
print('cantidad de numeros terminados en 5:', numeros_terminados_5)
