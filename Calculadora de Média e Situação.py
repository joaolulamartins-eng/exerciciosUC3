#Calculadora de Média e Situação
nota_1 = float(input("insira a nota 1:"))
nota_2 = float(input("Insira a nota 2:"))
calculo = (nota_1 + nota_2) / 2

if  calculo >= 7.0:
    print("Aprovado")
elif    calculo < 5 or calculo < 6.9:
    print("Recuperação")
else:
    print("Reprovado")