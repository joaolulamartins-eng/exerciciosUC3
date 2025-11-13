nivel_acesso = str(input("Insira 'A' se o seu nível de usuário for administrador e 'P' se for premium:"))
pontuaçao = int(input("insira o valor da sua pontuaçao:"))

if (nivel_acesso == 'A' or nivel_acesso == 'P') and pontuaçao > 750:
    print("Acesso liberado")
elif (nivel_acesso == 'A' or nivel_acesso == 'P') and 750 > pontuaçao:
    print("Acesso negado, pontuaçao baixa")
else:
    print("Acesso negado, usuario nao permitido")
