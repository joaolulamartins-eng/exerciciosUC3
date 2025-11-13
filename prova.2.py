#condicional
nivel_acesso = str(input("Insira 'A' se o seu nível de usuário for administrador, 'P' se for premium e 'O' se for outro:"))
pontuaçao = int(input("insira o valor da sua pontuaçao:"))

if nivel_acesso == 'O':
    print(f"Acesso Negado: Nível de acesso não autorizado.")
elif nivel_acesso == 'A' or nivel_acesso == 'P' and pontuaçao > 750:
    print(f"Acesso liberado: Bem vindo(a)!")
elif nivel_acesso == 'A' or nivel_acesso == 'P' and pontuaçao < 750:
    print(f"acesso negado. pontuaçao insuficiente")
else:
    print(f"erro desconhecido")