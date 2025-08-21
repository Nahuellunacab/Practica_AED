#Se necesita desarrolar un programa que permita calcular la suma de tres numeros.
#si el resultado es mayor a 10 dividir por 2( mostrar su resultado sin decimales),
#en caso contrario elevar su resultado al cubo

NUM1=int(input('primer numero:'))       #se ingresan los 3 numeros
NUM2=int(input('segundo numero:'))
Num3=int(input('tercer numero'))

Suma=NUM1+NUM2+Num3                     #hacemos la suma
print('la suma es:',Suma)
if Suma>10:
    Suma//2
    print('la suma es mayor a 10 y se divide por 2')
else:
    Suma**3
    print('la suma es menor a 10 y se eleva al cubo')




