# Con busqueda secuencial
def add_in_order(vec, numero):
    # Inicializar n y pos
    n = len(vec)
    pos = n
    # Recorrer secuencialmente
    for i in range(n):
        if numero < vec[i]:
            pos = i
            break
    # Agrega en la posicion el nuevo numero.
    vec[pos:pos] = [numero]


# Con busqueda binaria
def add_in_orderBB(vec, numero):
    n = len(vec)
    pos = n
    izq, der = 0, n - 1
    while izq <= der:
        c = (izq + der) // 2
        if vec[c] == numero:
            pos = c
            break
        if numero < vec[c]:
            der = c - 1
        else:
            izq = c + 1
    if izq > der:
        pos = izq
    vec[pos:pos] = [numero]
