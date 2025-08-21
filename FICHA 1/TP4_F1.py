#declaramos las variables
from matplotlib import pyplot as plt

a=int(input('ingrese el numero:'))

#declaramos los calculos que se van a realizar
b=a%10
c=a%100

#imprimimos los resultados en pantalla
print('el ultimo digito del numero es:',b,'los dos ultimos digitos del numero son:',c)

print("\U0001F917")
print("\U0001F600" * 80)

lista1 = [11,2,3,15,8,13,21,34]   # Declara lista1 con 8 valores
hola = plt.plot(lista1)   # Dibuja el gráfico
plt.title("Título")   # Establece el título del gráfico
plt.xlabel("abscisa")   # Establece el título del eje x
plt.ylabel("ordenada")   # Establece el título del eje y

print(hola)
__repr__()
