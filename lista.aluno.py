resposta_aluno = ['A', 'C', 'B', 'D', 'A']
gabarito_aluno = ['A', 'D', 'B', 'D', 'C']
acertos = 0
for i in range(len(resposta_aluno)):
    if  resposta_aluno[i] ==  gabarito_aluno[i]:
        acertos = acertos +1
print(acertos)