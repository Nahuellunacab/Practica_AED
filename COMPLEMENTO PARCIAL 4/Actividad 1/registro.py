import random


class Pelicula:

    def __init__(self, codigo, titulo, genero, calificacion):
        self.codigo = codigo
        self.titulo = titulo
        self.genero = genero
        self.calificacion = calificacion

    def __str__(self):
        cadena = 'Cód. {:>10} - Título: {:<40} - Género: {:<20} - Calificacióin: {:>1} estrellas' \
            .format(self.codigo, self.titulo, convertir_cod_genero(self.genero), self.calificacion)
        return cadena


def convertir_cod_genero(codigo):
    GENEROS = ('Infantil (0)', 'Comedia (1)', 'Romántico (2)', 'Drama (3)', 'Ciencia Ficción (4)', 'Otros (5)')
    descripcion = "N/A"

    if 0 <= codigo < len(GENEROS):
        descripcion = GENEROS[codigo]

    return descripcion


def read_aleatorio():
    """
    Crea UNA película con valores aleatorios
    :return: La película creada
    """
    TITULOS = ('El parcial misterioso', 'Python Kai',
               'Bits & bytes', 'Cuentos de terror',
               'Buscando Nemo (Versión binaria)', 'O(n) y su pandilla',
               'La negación del bit', 'Boole vs Moore', 'Kramer vs. Kramer',
               'La recursiva recursividad', 'El vector divino', 'Back to the vector',
               '27 horas (para aprobar)', '5 dálmatas')
    codigo = random.randint(10000, 50000)
    titulo = random.choice(TITULOS) + ' Parte ' + str(random.randint(1, 6))
    genero = random.randint(0, 5)
    calificacion = random.randint(1, 5)

    return Pelicula(codigo, titulo, genero, calificacion)

