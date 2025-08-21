#generador de direccion de mail
print('programa de generacion de mail automatico')
Name=(input('ingrese su nombre:'))
apelli=(input('ingrese su apellido:'))
dominio=(input('ingrese su dominio:'))

Name=Name.lower()
apelli=apelli.lower()
dominio=dominio.lower()
primera_letra_nombre=Name[0]
primera_letra_apellido=apelli[0]

if primera_letra_apellido != primera_letra_nombre:
    mail=primera_letra_nombre+apelli+'@'+dominio
else:
    mail=Name+'.'+apelli+'@'+dominio

print('el mail que se creo es el siguiente:',mail)











