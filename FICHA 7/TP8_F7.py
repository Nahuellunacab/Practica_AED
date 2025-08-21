# ESTADISTICA DE GUARDERIA NAUTICA

aporte_anual_velero = 0
aporte_anual_lancha = 0
mayor_cuota_velero = 0
nombre_mayor_cuota = ''
total_pago = 0
monto_velero = 0
monto_lancha = 0

cantidad_barcos_cargar = int(input('ingrese la cantidad de barcos que se va a cargar:'))

for i in range(cantidad_barcos_cargar):
    nombre = input('ingrese el nombre del barco:')
    barcos = input('datos de cada barco(velero/lancha):')
    monto_guarderia = int(input('ingrese el monto de mes de guarderia:'))
    total_pago += monto_guarderia
    if barcos == 'velero':
        monto_velero += total_pago
        if monto_guarderia > mayor_cuota_velero:
            mayor_cuota_velero = monto_guarderia
            nombre_mayor_cuota = nombre
    if barcos == 'lancha':
        monto_lancha += monto_guarderia

aporte_anual_velero = monto_velero * 12
aporte_anual_lancha = monto_lancha * 12
prom_veleros = (100 * total_pago) / monto_velero
prom_lanchas = (100 * total_pago) / monto_lancha
promedio_total = total_pago / cantidad_barcos_cargar

print('monto total anual aportado por los veleros:', aporte_anual_velero, '$')
print('monto anual aportado por las lanchas:', aporte_anual_lancha, '$')
print('el velero que mayor cuota mensual paga es:', nombre_mayor_cuota, 'su costo mensual es:', mayor_cuota_velero, '$')
print('valor promedio de cuota pagada por las embarcaciones:', promedio_total, '$')
print('promedio de monto mensual de lanchas:', prom_lanchas, '%')
print('promedio de monto mensual de veleros:', prom_veleros, '%')
