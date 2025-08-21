#Una empresa concesionaria de cabinas de peaje necesita un programa que le permita llevar
# estadísticas de las operatorias de los diferentes cobros realizados en sus puestos de peaje.
# De cada Cobro, se tiene un número identificatorio, el nombre del puesto que hizo el cobro (una
# cadena para describirlo, terminada en punto. Por ejemplo: “Autopista Carlos Paz.”, “Córdoba acceso
# norte.”, etc), el monto cobrado, el domino o patente del auto al que se le cobró (una cadena), y la
# hora en que se le cobró (para simplificar, un número entero entre 0 y 23). En base a lo anterior, realizar
# un programa completo que a través de un menú de opciones y aplicando las validaciones que usted considere
# necesarias, realice los siguientes puntos:
#1. Generar un arreglo de registros que contenga los datos de todos los cobros que la empresa realizó.
# Puede generarlo en forma manual o aleatoria. No se exige que el arreglo se genere en forma ordenada.
#2. Muestre el arreglo generado, a razón de un registro por línea en la consola de salida.
#3. Muestre un listado ordenado por número de identificación de los puestos, de menor a mayor, pero que sólo
#contenga los datos de los registros cuyo importe pagado sea menor a un valor m que se pasa como parámetro.
#4. Determine el monto acumulado que se cobró durante cada una de las 24 horas del día en las diferentes
# casillas de peaje (un total de 24 acumuladores). Pero muestre sólo los resultados que sean diferentes de
# 0 y que correspondan a horas nocturnas (horas entre las 20 y las 23, y entre las 0 y las 6).
#5. Genere un archivo binario con todos los registros de cobros que se hicieron desde un puesto de cobro
# cuyo número de identificación id se pasa como parámetro.
#6. Muestre el archivo generado en el punto 7, a razón de un registro por línea en la pantalla.
#7. Informar si se le ha cobrado un peaje a un auto cuya patente es un valor p, a una determinada hora h,
# siendo p y h dos valores pasados como parámetro. Si existe ese cobro, retorne el nombre del puesto que hizo
# el cobro, y muéstre ese nombre en pantalla. Si no existiera tal cobro, informar con un mensaje.
#8. Tome la cadena retornada en el punto 8 anterior, y determine cuántas palabras de esa cadena contienen al
# menos una letra mayúscula. Puede considerar que la cadena termina siempre con un punto, y que las palabras
# se separan entre ellas con un (y solo un) espacio en blanco. La cadena debe ser procesada caracter a caracter,
# a razón de uno por cada vuelta del ciclo que itere sobre ella.

from modtipo4 import *

def test():
    op=-1
    si=False
    v=None
    fd="datos.dat"
    res=None


    while op!=9:
        print()
        print("MENU DE OPCIONES:")
        print("1. generar un arreglo")
        print("2. mostrar el arreglo")
        print("3. mostar lisatdo ordenado por numero de identificacion  de los registros cuyo importe sea menor a"
              "m")
        print("4. determinar monto acumulado para cada hora y cada casilla del peaje")
        print("5. generar archivo binario con los registros de los cobros  que se hicieron desde un puesto c")
        print("6. mostrar el archivo generado")
        print("7. informar si se le cobro un peaje a un auto cuya pattente es p a una hora h")
        print("8. tomar la cadena anterior y determinar cuantas palabras contienen al menos una letra mayuscula")
        print("9. SALIR DEL MENU")
        print()
        op=int(input("ELEGIR UNA OPCION: "))

        if op==1:
            si=True
            n=validate(0)
            v=[]
            crear_arreglo(v,n)
        elif op==2:
            if si:
                mostrar_arreglo(v)
            else:
                print("PRIMMERO DEBE CARGAR EL PUNTO 1")
        elif op==3:
            if op:
                m=float(input("INGRESAR MONTO A COMPARAR :"))

                mostrar_ordenado(v,m)
            else:
                print("PRIMERO DEBE CARGAR EL PUNTO 1")
        elif op==4:
            if op:
                acum(v)
                #mostrar_acum(ac)
            else:
                print("PRIMERO DEBE CARGAR EL PUNTO 1")
        elif op==5:
            if si:
                id=int(input("INGRESAR NUMERO DE IDENTIFICCACION A COMPARAR:"))
                crear_archivo(v,fd,id)
            else:
                print("PRIMERO DEBE CARGAR EL PUNTO 1")
        elif op==6:
            mostrar_archivo(fd)
        elif op==7:
            if si:
                p=input("ingresar la patente del auto a buscar:")
                h=int(input("ingresar la hora a buscar: "))
                res=busqueda(v,p,h)
                if res!=None:
                    print("SI SE ENCONTRO")
                    print(" el nombre es:",res)
                else:
                    print("NO SE ENCONTRO")
            else:
                print("PRIMERO DEBE CARGAR EL PUNTO  1")
        elif op==8:
            if res!=None:
                analisis(res)
            else:
                print("DEBE REALIZAR EL PUNTO 7")
        elif op==9:
            print("USTED SALIO DEL MENU")
if __name__=="__main__":
    test()

