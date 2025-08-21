# Ventas por sucursal
print('VENTAS POR SUCURSAL')
ventas = int(input('ingrese el numero de ventas:'))

ventas_ingresadas = 0
total_de_ventas = 0
ventas_e = 0  # ventas del punto e
ventas_c = 0  # ventas del punto c
ventas_d = 0  # ventas del punto d
while ventas > 0:
    ventas_ingresadas += 1
    total_de_ventas += ventas
    if ventas < 50 and ventas < 100:
        ventas_e += 1
    elif ventas >= 100 and ventas <= 300:
        ventas_c += 1
    elif ventas >= 400 and ventas <= 600:
        ventas_d += 1
    ventas = int(input('ingrese el numero de ventas:'))

print('ventas ingresadas:', ventas_ingresadas)
print('total de ventas fue:', total_de_ventas)
print('ventas menores a 50:', ventas_e)
print('ventas entre 100 y 300:', ventas_c)
print('ventas entre 400 y 600:', ventas_d)
