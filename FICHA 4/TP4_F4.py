#GALERIA DE ARTE
cuadro1=float(input('año de creacion cuadro 1:'))
cuadro2=float(input('año de creacion cuadro 2:'))
cuadro3=float(input('año de creacion cuadro 3:'))

if cuadro1 and cuadro2 and cuadro3 < 1901:
    print('los cuadros son anteriores al siglo 20')
else:
   if cuadro1 or cuadro2 or cuadro3 > 1900:
       print(' no todos los cuadros son anteriores al siglo 20')
   else:
       print('ningun cuadro es anterior al siglo 20')

if cuadro1 and cuadro2 and cuadro3 < 2012:
    print('renovar stock')
else:
    if cuadro1 > 2012:
        print(f'el cuadro 1 tiene menos de 10 años de antiguedad')
    if cuadro2 > 2012:
        print(f'el cuadro 2 tiene menos de 10 años de antiguedad')
    if cuadro3 >2012:
        print(f'el cuadro 3 tiene menos de 10 años de antiguedad')
