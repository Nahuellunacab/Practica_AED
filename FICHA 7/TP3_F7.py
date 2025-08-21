# SUELDOS Y AGUINALDO

cantidad_sueldos = 12
sueldo_mayor = 0
sueldo_menor = 99999999999999999999999999999
sueldo_total1 = 0
sueldo_total2 = 0
mes = 0
meses = 'Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre'
for i in range(cantidad_sueldos + 1):
    sueldos = int(input('ingrese el sueldo del vendedor:'))
    if sueldo_mayor < sueldos:
        sueldo_mayor = sueldos
    elif sueldo_menor > sueldos:
        sueldo_menor = sueldos
        mes = meses[i]
    if i <= 6:
        sueldo_total1 += sueldos
    elif i > 6:
        sueldo_total2 += sueldos
aguinaldo = sueldo_mayor / 2
promedio1 = sueldo_total1 / 6
promedio2 = sueldo_total2 / 6
print('aguinaldo:', aguinaldo)
print('mes en el que recibio el sueldo mas bajo:', mes)
print('sueldo promedio del semestre 1:', promedio1)
print('sueldo promedio del semestre 1:', promedio2)
print('sueldo mas bajo:', sueldo_menor)
