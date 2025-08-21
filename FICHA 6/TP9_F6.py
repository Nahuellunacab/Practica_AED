# COMISION DE VENDEDORES
print('\t\t\t\t\t\t\t\t\t\tCOMISION DE VENDEDORES')
print('Categoria 1: cobra comision de 10%. \nCategoria 2: cobra comision de 20%.')
print('Categoria 3: cobra comision de 30%. \nCategoria 4:cobra comision de 40%.')
categoria = int(input('ingrese la categoria del vendedor(termina con 0): '))

total_cobro = 0
comision1 = 0
comision2 = 0
comision3 = 0
comision4 = 0
total_de_comisiones = 0

while 0 < categoria < 5:
    total_de_comisiones += 1
    total_venta = int(input('ingrese el total de ventas:'))
    if categoria == 1:
        total_cobro = total_venta * 0.10
        comision1 += 1
    elif categoria == 2:
        total_cobro = total_venta * 0.20
        comision2 += 1
    elif categoria == 3:
        total_cobro = total_venta * 0.30
        comision3 += 1
    elif categoria == 4:
        total_cobro = total_venta * 0.40
        comision4 += 1
    print('cobro de comision:', total_cobro)
    print('Categoria 1: cobra comision de 10%. \nCategoria 2: cobra comision de 20%.')
    print('Categoria 3: cobra comision de 30%. \nCategoria 4:cobra comision de 40%.')
    categoria = int(input('ingrese la categoria del vendedor(termina con 0): '))

print('total de comisiones a pagar:', total_de_comisiones)
print('total de ventas de comision 1:', comision1)
print('total de ventas comision 2:', comision2)
print('total de ventas comision 3:', comision3)
print('total de ventas comision 4:', comision4)
