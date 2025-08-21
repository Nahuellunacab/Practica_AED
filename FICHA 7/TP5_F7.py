# NUMEROS ENTEROS

n = int(input('Ingrese una cantidad de numeros a procesar: '))
positivos_acum = 0
positivos_cont = 0
bandera_positivos = True
bandera_neg = True
mayor_negativo = None
menor = None
segundo_menor = None

for i in range(n):
    num = int(input('Ingrese un numero: '))
    if num > 0:
        bandera_positivos = False
        positivos_acum += num
        positivos_cont += 1
    if num < 0 and (mayor_negativo is None or num > mayor_negativo):
        mayor_negativo = num
    if n >= 2:
        if menor is None or num < menor:
            segundo_menor = menor
            menor = num
        elif segundo_menor is None or num < segundo_menor:
            segundo_menor = num

if n >= 2:
    print('El segundo menor es:', segundo_menor)
if n >= 1 and not bandera_positivos:
    promedio = positivos_acum / positivos_cont
    print('El promedio de los numeros positivos es: ', promedio.__round__(2))
if not bandera_neg:
    print('El mayor de los numeros negativos ingresados es: ', mayor_negativo)

