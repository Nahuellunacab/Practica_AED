"""
                         Analyzed Temperature's
El Servicio Metereológico Nacional solicitó un programa que mediante un menu de opciones,
permita analizar las amplitudes térmicas desde diferentes puntos de vista, para ello las
opciones a las que el programa debe responder son:

- Cargar n analisis térmicos (n ingresado por el usuario), cuyos datos son: región, mes
  (numero del 1 al 12), temperatura máxima, temperatura mínima.
- Permitir informar la temperatura máxima promedio en el primer semestre
- Permitir informar la región y el mes en que se registró la menor mínima del año
- Salir
"""


class Temperatura:
    def __init__(self, region, mes, maxima, minima):
        self.region = region
        self.mes = mes
        self.maxima = maxima
        self.minima = minima


def to_String(arreglo):
    res = 'Region: ', arreglo.region
    res += 'Mes: ', arreglo.mes
    res += 'temperatura maxima: ', arreglo.maxima
    res += 'temperatura minima: ', arreglo.minima
    return res


def principal():
    menu = '1 - Cargar datos de temperaturas.\n' \
               '2 - Temperatura maxima promedio en primer semestre. \n' \
               '3 - Informar region y mes de la menor minima temperatura del año.\n' \
               '4 - Salir.\n'
    eleccion = 0
    while eleccion != 4:
        print(menu)
        eleccion = int(input('Ingrese la opcion que desee elegir: '))
        if eleccion == 1:
            n = int(input('Ingrese la cantidad de temperaturas que desee ingresar: '))
            for i in range(n):
                pass
        elif eleccion == 2:
            pass
        elif eleccion == 3:
            pass


if __name__ == '__main__':
    principal()


