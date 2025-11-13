matriz = [[1,2,11,4],
          [5,6,7,10],
          [9,1,1,14],
          [6,12,5,1]]
conta = 0
for i in range(len(matriz)):
    for j in range(len(matriz)):
        if matriz[i][j] > 10:
         conta += 1
print(conta)