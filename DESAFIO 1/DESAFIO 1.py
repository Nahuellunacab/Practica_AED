#cargamos por teclado la cantidad de segundos que pasaron
Segundos= int(input('ingrese la cantidad de segundos transcurridos del evento:'))

horas= Segundos//3600           #horas
sobrante1= Segundos%3600        # segundos sobrantes que luego se pasan a minutos
minutos= sobrante1//60          #minuto
segundos=sobrante1%60           #segundos

print(horas,'horas',minutos,'minutos',segundos,'segundos')
