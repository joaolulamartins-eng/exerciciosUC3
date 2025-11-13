#while
lista = int(input("insira o primeiro número:"))
soma = lista
while lista != 0:
    lista = int(input("insira o proximo número:"))
    soma += lista
print("O resultado da soma é:", soma)