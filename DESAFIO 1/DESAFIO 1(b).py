horas=int(input('horas: ' ))
minutos=int(input('minutos:'))
segundos=int(input('segundos: '))


seg1=horas*3600
seg2=minutos*60

resultado= seg1+seg2+segundos


print('la cantidad de segundos es:',resultado)
