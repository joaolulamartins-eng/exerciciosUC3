#fatorial

numero = int(input("Inisra o número desejado:"))
n = numero
while numero != 1:
    n *= numero-1
    numero -= 1
print("O resultado é:", n)