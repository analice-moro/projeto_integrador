alunos = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"] # alunos: list[str] = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"]
notas = [8, 7, 6, 5, 4.2] #notas: list[float] ou notas: list[int]
presencas = [True, True, False, False, True] # presencas: list[bool]

print("Lista inicial:", alunos)
#print(notas[3])
#print(presencas[4])

alunos[1] = "Beatriz" # substituir algum valorda lista
print("Substituir valor:", alunos)
print(len(notas)) # imprime o tamanho da lista

alunos.append("Fabi") # adiciona um elemento no fim do vetor
print("Append:", alunos)

alunos.insert(0, "Alice") # adiciona um elemento na posição escolhida do vetor
print("Insert:", alunos)

alunos.pop() #remove o último valor do vetor
print("Pop:", alunos)

alunos.remove("Ana") # remove a primeira ocorrência de um valor específico do vetor
print("Remove:", alunos)