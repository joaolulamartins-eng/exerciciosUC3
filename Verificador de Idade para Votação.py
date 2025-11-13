#Verificador de Idade para Votação
idade = int(input("Inisra a idade do usuario:"))
if  idade >= 18 and idade <= 69:
    print("obrigada a votar")
elif    idade == 16 or idade == 17 or idade > 70:
    print("Voto opcional")
else:
    print("Não pode votar")