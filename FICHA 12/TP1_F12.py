"""
PLUVIOMETRO
Se ha solicitado un programa que permita cargar las precipitaciones promedio en cada mes del país,
en base a esos datos armar un menú de opciones que permita:

1- Determinar el promedio anual de lluvias
2- Determinar el promedio de lluvias para un determinado trimestre
3- Determinar el mes más seco del año
4- Determinar los meses del año en los que llovió más que el promedios de lluvia de todo el año.
"""


def promedio(total, datos):
    return datos / total


def test():
    total_temperaturas = 0
    v = []
    meses = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre',
             'octubre', 'noviembre', 'diciembre']
    contador = 0
    while contador < 12:
        for i in meses:
            print('ingrese el promedio de precipitaciones del mes', i, ':')
            datos = int(input('promedio:'))
            contador += 1
            v.append(datos)
            total_temperaturas += datos




    opcion = 0
    while opcion != 5:
        print('\n', '-' * 100)
        print('\nMENU DE OPCIONES:\n'
              '1- Ver el promedio anual de lluvias.\n'
              '2- Ver promedio de lluvia en un trimestre.\n'
              '3- Ver cual fue el mes mas seco del año.\n'
              '4- Ver cual fue el mes en el que llovio mas que en el promedio de todo el año.\n'
              '5- Salir\n')
        opcion = int(input('ingrese su numero de opcion a elegir: '))
        if opcion == 1:
            promedio_total = promedio(len(v), total_temperaturas)
            print('El promedio anual de lluvias en todo el pais fue de: ', promedio_total)
        elif opcion == 2:
            meses_trimestre = []
            print('A continuacion se detalla los meses con sus respectivos numeros, por favor\n'
                  'ingrese el numero de mes que desee seleccionar 3 veces:\n'
                  '1 - Enero.\n'
                  '2 - Febrero. \n '
                  '3 - Marzo.\n'
                  '4 - Abril.\n'
                  '5 - Mayo.\n'
                  '6 - Junio\n'
                  '7 - Julio\n'
                  '8 - Agosto.\n'
                  '9 - Septiembre.\n'
                  '10 - Octubre.\n'
                  '11 - Noviembre\n'
                  '12 - Diciembre.\n')
            for i in range(3):
                elec_trimestre = int(input('ingrese la eleccion de mes: '))
                elec_trimestre -= 1
                meses_trimestre.append(meses[elec_trimestre])
            print(meses_trimestre, end='-')

        elif opcion == 3:
            print()
        elif opcion == 4:
            print()




if __name__ == '__main__':
    test()
