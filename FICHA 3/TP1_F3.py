# plazo fijo

print('el interes pactado es de 2.3%')
a = int(input('inserte la cantidad de dinero que deposita en plazo fijo:'))
b = int(input('inserte la cantidad de meses de duracion:'))

ganancia = (a*b)*0.023
tasafija = b*20
saldo = a+ganancia-tasafija


print('el saldo que va a tener en su cuenta es de:', saldo, 'pesos', '\nla tasa fija cobrada es de:', tasafija, 'pesos')
