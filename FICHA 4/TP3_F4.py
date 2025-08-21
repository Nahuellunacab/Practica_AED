#jornal de un operario
print('jornal de un operario')

codigo_de_turno=float(input('codigo de turno:'))       # 1=diurno   2=nocturno
horas_de_trabajo=float(input('horas de trabajo:'))


if  codigo_de_turno==1 :
    cobra=horas_de_trabajo*35.50
    print('el monto a cobrar es de:',cobra)
elif codigo_de_turno==2:
    cobra=horas_de_trabajo*40.60
    print('el monto a cobrar es de:',cobra)
else:
    print('el codigo ingresado es incorrecto')










