def dizer_ola():
    print("Olá! Seja bem-vindo!")
def calcular_media():
    print(" Cálculo de Média")
    n1 = float(input("Digite a primeira nota: "))
    n2 = float(input("Digite a segunda nota: "))
    media = (n1 + n2) / 2
    print("A média é:", media, )
def menu():
    opcao = 0

    while opcao != 3:
        print("===== MENU PRINCIPAL =====")
        print("1 - Dizer Olá")
        print("2 - Calcular Média")
        print("3 - Encerrar")
        opcao = int(input("Escolha uma opção: "))

        if opcao == 1:
            dizer_ola()
        elif opcao == 2:
            calcular_media()
        elif opcao == 3:
            print(" Saindo do programa... Até logo!")
        else:
            print("Opção inválida! Tente novamente.")
menu()