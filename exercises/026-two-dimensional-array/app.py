# Your code here
def two_dimensional_list(x,y):
    matrix = []
    for i in range(x):
        fila = []
        for j in range(y):
            valor = i*j
            fila.append(valor)
        matrix.append(fila)
    return matrix

print(two_dimensional_list(3,5))

