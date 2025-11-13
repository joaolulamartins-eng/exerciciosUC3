#sutuação do carro
combustível = int(input("Insira o nível de combustível em LITROS:"))
pneu = input("informe se o pneu esta furado com S ou N:")

if  combustível > 10 and pneu == "S":
    print("pronto para viagem")
elif    combustível > 10 and pneu == "N":
    print("Precisa de manutenção")
else:
    print("Informações incorretas")