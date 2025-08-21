print('programa para convertir un pie en diferentes unidades')

#declaramos la variable
a=int(input('ingrese el valor en pies:'))

#hacemos los calculos
y= a/3     #yardas
p=a*12      #pulgadas
cm=a*30.48  #centimetros
mts=a*0.3048#metros

#imprimimos los resultados en pantalla
print('yardas:',y,
      'pulgadas:',p,
      'centimetros:',cm
      ,'metros:',mts)
