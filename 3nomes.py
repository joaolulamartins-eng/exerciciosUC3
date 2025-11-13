#nomes
nome1 = ["J","o","a","o"]
nome2 = ["A","n","a"]
nome3 = ["E","d","u","a","r","d","a"]
resultado1 = 0
resultado2 = 0
resultado3 = 0
for i in range(0,4,1):
     if nome1[i] == "A" or  nome1[i] == "a" or nome1[i] == "e" or nome1[i]=="E":
         resultado1 += 1
print(resultado1)
for i in range(0,3,1):
     if nome2[i] == "A" or  nome2[i] == "a" or nome2[i] == "e" or nome2[i]=="E":
         resultado2 += 1
print(resultado2)
for i in range(0,7,1):
     if nome3[i] == "A" or  nome3[i] == "a" or nome3[i] == "e" or nome3[i]=="E":
       resultado3 += 1  
print(resultado3)