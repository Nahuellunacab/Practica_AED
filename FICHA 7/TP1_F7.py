# CICLISTAS

n = int(input('ingrese el numero de ciclistas: '))

ganador_tiempo = 'none'
ganador_nombre = ''
tiempo_total = 0

for i in range(n):
    print('ciclista:', i)
    nombre = input('ingrese el nombre del ciclista:')
    tiempo = int(input('ingrese al tiempo:'))
    if ganador_tiempo == 'none' or tiempo < ganador_tiempo:
        ganador_tiempo = tiempo
        ganador_nombre = nombre
    tiempo_total += tiempo


if n > 0:
    record = int(input('ingrese el record actual: '))
    if ganador_tiempo < record:
        print('el ganador supero el record !!!')
    else:
        print('el ganador no supero el record')
    promedio = tiempo_total // n
    print('el tiempo promedio de todos los ciclistas:', promedio)

print('el ciclista ganador es:', ganador_nombre, 'el tiempo es:', ganador_tiempo)
