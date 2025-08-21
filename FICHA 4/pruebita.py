a = 0
num = int(input('Ingrese un número: '))
if num < 0:
 a = a + 1
num = int(input('Ingrese otro: '))
if num < 0:
 a = a + 1
num = int(input('Ingrese otro: '))
if num < 0:
 a = a + 1
print('Cantidad de negativos cargados:', a)
