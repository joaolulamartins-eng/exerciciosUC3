#Cálculo de Desconto em Compras
valor = int(input("Valor total da compra:"))
pagamento = str(input("Informe se o pagamento é a vista, cartão de crédito ou parcelado:"))
a_vista = valor * 0.9
crédito = valor
parcelado = valor * 5 / 100 + valor

if pagamento == "a vista":
    print("O valor a ser pago é:", a_vista)
elif pagamento == "cartão de crédito":
    print("O valor a ser pago é", crédito)
elif pagamento == "parcelado":
    print("o valor a ser paga é:", parcelado)
else:
    print("ERRO")