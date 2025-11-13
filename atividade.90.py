def criarsenha():
    print("Criação de Senha")
    print("A senha deve ter pelo menos 1 letra maiúscula e 1 número.\n")
    while 1: 
        senha = input("Digite sua senha: ")
        tem_maiuscula = 0
        tem_numero = 0
        i = 0
        while i < len(senha):
            c = senha[i]
            if c >= 'A' and c <= 'Z':
                tem_maiuscula = 1
            if c >= '0' and c <= '9':
                tem_numero = 1
            i = i + 1
        if tem_maiuscula == 1 and tem_numero == 1:
            print(" Senha criada com sucesso!")
            break
        else:
            print(" Senha inválida. Tente novamente.\n")
print(criarsenha())