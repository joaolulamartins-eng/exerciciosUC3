#numero e notas
alunos = []
nota1 = []
nota2 = []
media = []
for i in range(6):
    alunos.append(input("Informe o nome dos alunos: "))
    nota1.append(float(input("Informe a primeira nota do alunos: ")))
    nota2.append(float(input("Informe a segunda nota do aluno: ")))
    media.append((nota1[i]+nota2 [i]) / 2)
    if media[i]> 5:
        print(f"Aprovado")
    else:
        print(f"Reprovado")