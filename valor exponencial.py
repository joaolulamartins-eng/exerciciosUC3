#valor exponencial
X = int(input("Insira o valor de X:"))
Y = int(input("Insira o valor de Y:"))

resultado = X

for i in range( Y - 1 ):
    resultado = resultado * X
print(resultado)