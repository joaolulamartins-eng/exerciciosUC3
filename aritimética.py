#Progressao Aritimética e Geométrica
decisao = str(input("Escolha 'A' para aritimética e 'G' para geométrica:"))
valor_inicial = int(input("Insira o valor inicial:"))
razao = int(input("Insira o valor da razao:"))
termos = int(input("Insira a quantidade de termos que deseja exibir:"))
i = 0
while termos >= i:
    if decisao == 'A':
        print(valor_inicial)
        valor_inicial += razao
    elif decisao == 'G':
        print(valor_inicial)
        valor_inicial *= razao
    
    i+=1

        
