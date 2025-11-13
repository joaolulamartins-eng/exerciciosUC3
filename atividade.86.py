numero = 7
tentativa = float(input("Insira um numero como tentativa: "))
while tentativa != 7:
    if tentativa > 7:
        tentativa = float(input("tente um número menor: "))
    elif tentativa < 7:
            tentativa = float(input("tente um número maior: "))
    else: tentativa == 7
print("resposta correta")

