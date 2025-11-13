#vendas
resultado_total= 0
vendedor_B = 0
matriz = [[1200, 1500, 1000],
         [2100, 1900, 2500],
         [900, 1400, 1100]]
for i in range(len(matriz)):
    for j in range(len(matriz)):
       resultado_total += matriz[i][j]
       if i == 1:
        vendedor_B += matriz[i][j]
print(resultado_total)
print(vendedor_B)