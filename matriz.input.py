#matriz input\
linhas = int(input("Numero de linhas:"))
colunas = int(input("Numero de colunas:"))
matriz = []
linha_inteira = []
for i in range(linhas):
    for j in range(colunas):
        valor = int(input(f"Insira valor para:[{i}][{j}]"))
        linha_inteira.append(valor)
    matriz.append(linha_inteira)
    linha_inteira = []
print(matriz)