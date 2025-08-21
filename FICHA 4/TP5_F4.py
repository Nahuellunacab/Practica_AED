#TEMPERATURA DIARIA

temp1=float(input('ingrese temperatura 1:'))
temp2=float(input('ingrese temperatura 2:'))
temp3=float(input('ingrese temperatura 3:'))

prom=(temp1+temp2+temp3)/3

print('la temperatura promedio es de:',prom,'grados')

if temp1>prom and temp2>prom and temp3>prom:
    print('si existe una temperatura mayor al promedio')
else:
    print('no existe ninguna temperatura mayor a la del promedio')
