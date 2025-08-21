# OPERACION DE ORDEN CON 3 NUMEROS.

primero = int(input('ingrese el primer numero:'))
segundo = int(input('ingrese el segundo numero:'))
tercero = int(input('ingrese el tercer numero:'))

may = 0
men = 0
medium = 0


if primero > segundo and primero > tercero:
    print('el primer numero es el mayor:', primero)
    may = primero
    if segundo < tercero:
        men = segundo
        medium = tercero
    else:
        men = tercero
        medium = segundo
elif segundo > tercero and segundo > primero:
    print('el segundo numero es el mayor:', segundo)
    may = segundo
    if tercero < primero:
        men = tercero
        medium = primero
    else:
        men = primero
        medium = tercero
elif tercero > segundo and tercero > primero:
    print('el tercer numero es el mayor:', tercero)
    may = tercero
    if segundo < primero:
        men = segundo
        medium = primero
    else:
        men = primero
        medium = segundo

elif primero == segundo and primero == tercero:
    print('los tres numeros son iguales')

div = may % medium
if div == men:
    print('si, el menor es el resto de la division entre los dos numeros:',men)
