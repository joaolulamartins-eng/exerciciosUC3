#Alistamento Militar 
sexo = str(input("Insira M para o sexo masculino ou F para o feminino:"))
altura = float(input("Coloque sua altura em metros:"))

if  sexo == "M" and altura >= 1.70:
    print("Apto")
elif    sexo == "F" and altura >= 1.60:
    print("Apto")
else:
    print("Inapto")