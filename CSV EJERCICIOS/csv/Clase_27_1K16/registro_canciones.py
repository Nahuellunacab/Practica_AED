class Cancion:

    def __init__(self, puesto, artista, nombre):
        self.puesto = puesto
        self.artista = artista
        self.nombre = nombre

    def __str__(self):
        cadena = 'Puesto: {:>3} - Artista: {:>50} - Tema: {:>50}'\
            .format(self.puesto, self.artista, self.nombre)
        return cadena
