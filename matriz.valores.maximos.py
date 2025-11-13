print("Insira o valor dos elementos da sua primeira matriz:")
matriz = []
linha = []
for i in range(4):
    for j in range(4):
        valor = int(input(f"Insira o valor de linhas e colunas na sua primeira matriz: [{i}][{j}]"))
        linha.append(valor)
    matriz.append(linha)
    linha = []
print(matriz)

print("Insira o valor dos elementos da sua segunda matriz:")
matriz1 = []
linha = []
for i in range(4):
    for j in range(4):
        valor = int(input(f"Insira o valor de linhas e colunas na sua segunda matriz: [{i}][{j}]"))
        linha.append(valor)
    matriz1.append(linha)
    linha = []
print(matriz1)

print("Terceira matriz")
matriz2 = [[0,0,0,0],
           [0,0,0,0],
           [0,0,0,0],
           [0,0,0,0]]
for i in range(4):
    for j in range(4):
        if matriz[i][j] > matriz1[i][j]:
            matriz2[i][j] = matriz[i][j]
        else:
            matriz2[i][j] = matriz1[i][j]
print(matriz2)