def mostrar01(n):
    if n > 0:
        print('Mensaje numero', n)
        mostrar01(n - 1)


def mostrar02(n):
    if n > 0:
        mostrar02(n - 1)
        print('Mensaje numero', n)


mostrar01(5)
print()
mostrar02(5)
