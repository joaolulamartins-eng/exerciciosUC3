#faixa etaria prioritaria
idade = int(input("Insira sua idade:"))

if  idade < 10 or idade > 60:
    print("Grupo prioritário")
else:
    print("Grupo comum")