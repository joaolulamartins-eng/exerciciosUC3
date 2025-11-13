#3 numeros
numero1 = float(input("Insira o primeiro numero:"))
numero2 = float(input("Insira o segundo numero:"))
numero3 = float(input("Insira o terceiro numero:"))

if   numero1 > numero2  and numero1 > numero3:
    print("O maior numero é o numero", numero1)
elif    numero3 > numero2 and numero3 > numero1:
    print("O maior numero é o numero",  numero3)
else: 
    print("O maior numero é o", numero2)

if   numero1 < numero2 and numero1 < numero3:
    print("O menor numero é o numero", numero1)
elif    numero3 < numero2 and numero3 < numero1:
    print("O menor numero é o numero",  numero3)
else: 
    print("O menor numero é o", numero2)