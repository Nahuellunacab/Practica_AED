def generar_matriz(vec):
    mat = [[0] * 15 for _ in range(10)]  # 10x15        primero de columnas despues de filas
    for i in range(len(vec)):
        fila = vec[i].tipo_mueble
        columna = vec[i].tipo_materia
        mat[fila][columna] += 1                     # Generacion correcta

    # Mostrar matriz

    for i in range(len(mat)):                       # Fila
        for j in range(len(mat[i])):                # Columna
            if mat[i][j] != 0:
                print('Tipo mueble: ', str(i), 'Tipo de materia prima: ', str(j), '---->', mat[i][j])
