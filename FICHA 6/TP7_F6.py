# CENSO

sexo = input('ingrese el sexo(m/f):')


conteo = 0
femenino = 0
masculino = 0
mas_habitantes = 0
edad_escolar = 0
anciano = 0

while sexo == 'm' or sexo == 'f':
    edad = int(input('ingrese la edad:'))
    conteo += 1
    if sexo == 'm':
        masculino += 1
        if edad >= 80:
            anciano += 1
    elif sexo == 'f':
        femenino += 1
        if 4 <= edad <= 18:
            edad_escolar += 1
    sexo = input('ingrese el sexo(m/f):')

if masculino > femenino:
    mas_habitantes = masculino
    print('la mayoria de habitantes son masculinos:', masculino, '/', femenino)
elif masculino < femenino:
    mas_habitantes = femenino
    print('la mayoria de habitantes son masculinos:', femenino, '/', masculino)
elif masculino == femenino:
    print('la cantidad de habitantes es la misma para cada sexo:', masculino, '/', femenino)

print('cantidad de mujeres en edad escolar:', edad_escolar)
print('cantidad de hombres mayores a 80 años:', anciano)
