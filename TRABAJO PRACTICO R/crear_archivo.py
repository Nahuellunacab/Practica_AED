import random


def principal():
    nombre_archivo = 'musica.csv'
    titulos = ['Rockstar', 'Amor salvaje', 'Salimo de noche', 'Unfollow', 'Pepas', 'Feel me??', 'Sabe',
               'Curame', 'Loco', 'Paris', 'Volvi', 'La mora', 'Soy cordobes', 'Colocao', 'Shivers',
               'Perfect', 'Photograph', 'Sing', 'Drunk', 'Dive']

    m = open(nombre_archivo, 'wt')
    for i in range(len(titulos)):
        parcial = str(titulos[i]) + ',' + str(random.randint(0, 5)) + ',' + str(random.randint(0, 4))
        parcial += '\n'
        m.write(parcial)
    m.close()
    print('Archivo creado con exito.')


if __name__ == '__main__':
    principal()
