# TITO EL ROBOT
import random
x = random.randint(-50, 50)
y = random.randint(-50, 50)
valor_x = x
valor_y = y
print('la ubicacion de TITOBOT ES:', '(', valor_x, ',', valor_y, ')')
menu = 'Menu de opciones\n' \
       '*************************************\n' \
       '1- girar al norte y avanzar diez pasos.\n' \
       '2- girar al sur y avanzar 20 pasos.\n' \
       '3- girar al este y avanzar 10 pasos.\n' \
       '4- girar al oeste y avanzar 20 pasos\n'
print(menu)

opcion = int(input('ingrese la opcion a seleccionar para su TITOBOT:'))


while opcion != 0:
    if opcion != 1 and opcion != 2 and opcion != 3 and opcion != 4:
        print('ERROR, VUELVA A INGRESAR SU OPCION')
    if opcion == 1:
        valor_y += 10
    if opcion == 2:
        valor_y -= 20
    if opcion == 3:
        valor_x += 10
    if opcion == 4:
        valor_x -= 20
    print('la ubicacion de TITOBOT ES:', '(', valor_x, ',', valor_y, ')')
    print(menu)
    opcion = int(input('ingrese la opcion a seleccionar para su TITOBOT:'))
