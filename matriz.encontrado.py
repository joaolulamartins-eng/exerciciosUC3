#matriz encontro
matriz = [[0, 0, 0, 0, 0],
          [0, 0, 0, 0, 0],
          [0, 0, 0, 0, 0],
          [0, 0, 0, 0, 11],
          [0, 0, 0, 0, 0]]

numero_guardado = int(input("Insira o numero procurado:"))
posiçao_l = "nao encontrado"
posiçao_c = "nao encontrado"

for i in range(len(matriz)):
    for j in range(len(matriz)):
        if matriz[i][j] == numero_guardado:
            posiçao_l = i
            posiçao_c = j
print(posiçao_c, posiçao_l)