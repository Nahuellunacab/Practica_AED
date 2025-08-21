print('programa para saber el precio de su viaje en omnibus')
# definimos las variables
a = int(input('el precio del boleto base es de:'))
b = int(input('ingrese la distancia que va a recorrer en kilometros:'))
c = b * 0.30  # se cobra el valor por kilometro
d = a + c  # se muestra el monto total de la compra

print('el valor de su viaje es de:', d)


