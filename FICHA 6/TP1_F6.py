# COMPLEJO DE CINES

espectadores = int(input('ingrese el numero de espectadores ( termina con 0): '))


total_funciones = 0
total_espectadores = 0
funcion_con_descuento = 0
funcion_normal = 0
monto= 0


while espectadores != 0:
    total_funciones += 1
    dia = input('descuento (s/n):')
    if dia == 's':
        funcion_con_descuento += 1
        total_espectadores += espectadores
        precio = 50
    elif dia == 'n':
        funcion_normal += 1
        total_espectadores += espectadores
        precio = 75
    espectadores = int(input('ingrese el numero de espectadores ( termina con 0): '))
    monto += precio * espectadores


porcentaje1 = (100 * funcion_normal) / total_funciones
porcentaje2 = (100 * funcion_con_descuento) / total_funciones

print('total de espectadores en el dia:', total_espectadores)
print('total de recaudado en el dia:', monto, 'pesos')
print('total de funciones en el dia:', total_funciones)
print('funciones con descuento:', funcion_con_descuento, 'funciones', 'funcion normal:', funcion_normal, 'funciones')
print(' porcentaje de funciones normales:', porcentaje1, '%')
print('porcentaje de funciones con descuento', porcentaje2, '%')












