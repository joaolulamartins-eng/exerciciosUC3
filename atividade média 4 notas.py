#atividade média
nota1 = float(input("Insira a nota do primeiro bimeste:"))
nota2 = float(input("Inisra a nota do segundo bimestre:"))
nota3 = float(input("Insira a nota do terceiro bimestre:"))
nota4 = float(input("Insira a nota do quarto bimestre:"))

média = (nota1 + nota2 + nota3 + nota4) /4

if  média>=7.0:
    print("aluno aprovado, sua nota foi:", média)
else:
    print("aluno reprovado, sua nota foi:", média)