#validação de login
user = str(input("INSIRA O NOME DE USUARIO:"))
pass_1 = input("INSIRA SUA SENHA:")

user2 = "admin"
pass2 = "12345"

if  user == user2 and pass_1 == pass2:
    print("ACESSO CONCEDIDO")
else:
    print("ACESSO NEGADO")