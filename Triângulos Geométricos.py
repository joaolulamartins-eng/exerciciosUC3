#Triângulos Geométricos
l1 = float(input("Insira o cumprimento do primeiro lado do triangulo:"))
l2 = float(input("Insira o cumprimento do segundo lado do triangulo:"))
l3 = float(input("Insira o cumprimento do terceiro lado do triangulo:"))

if  l1 == l2 == l3:
    print("Triangulo equilatero")
elif    l1 != l2 != l3:
    print("Triangulo escaleno")
else:
    print("Triangulo Isósceles")