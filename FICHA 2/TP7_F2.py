print('votacion en el congreso')
a=int(input('ingrese el valor de a:'))
b=int(input('ingrese el valor de b:'))
total= a+b
porfav= (a*100)/total
porcon= (b*100)/total

print('el porcentaje a favor es de:',porfav,'%','el porcentaje en contra es de:',porcon,'&')
