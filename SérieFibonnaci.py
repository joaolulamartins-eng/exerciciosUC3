#Fibonnaci
n = int(input("Inisira o numero desejado:"))
b = 0
a = 1
for i in range(n):
    resultado = a + b
    print(resultado)
    a,b = b,a+b