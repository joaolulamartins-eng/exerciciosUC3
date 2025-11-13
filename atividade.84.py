soma = 0
numeros = int(input("Digite o numero que tu quiser: "))
while numeros != 0:
    soma = soma + numeros
    numeros = int(input("Digite o número que tu quiser: "))
print(f"O resultado é: [{soma}]")