"""
Multas de tránsito
Se necesita desarrollar un script que permita procesar las n multas de tránsito labradas
el último fin de semana en las rutas de la provincia. Para ello se pide cargar un arreglo con
los n códigos de infracción, valores comprendidos en [1:20], junto con los importes en pesos de
los cincos tipos de infracciones, tal como se indica en la siguiente tabla:

Código Tipo de infracción
[1,6, 11,16] 1
[2,7, 12,17] 2
[3,8, 13,18] 3
[4,9, 14,19] 4
[5,10,15,20] 0

Con los datos cargados en los arreglos se pide:
-Generar un tercer vector con los Importes totales facturados por tipo de infracción
-Determinar el código de infracción que más apareció en las multas y la cantidad de multas labradas
para dicho código.
-Informar el importe total facturado durante el fin de semana.
"""
