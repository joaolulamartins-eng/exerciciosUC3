usuario = str(input("Insira o seu tipo de usuário (sócio ou visitante):"))
idade = int(input("insira sua idade:"))
pagamento = str(input("Informe se o pagamento esta em dia ou atrasado:"))

if  pagamento == "em dia" and usuario == "sócio" or  usuario == "visitante" and idade > 60:
    print("acesso liberado")
elif  usuario == "sócio" and pagamento == "atrasado" or usuario == "visitante" and idade < 60 and idade > 18:
    print("Acesso restrito")
else:
    print("acesso negado")