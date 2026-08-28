nomes_alunos = ["Aredhel", "Maedros", "Beleg", "Finrod", "Lúthien"]

print("Lista inicial:", nomes_alunos)
print("Primeiro aluno:", nomes_alunos[0])
print("Último aluno:", nomes_alunos[len(nomes_alunos) - 1])

nomes_alunos[2] = "Maglor"
nomes_alunos.append("Fëanor")

print("Lista atualizada:", nomes_alunos)
print("Quantidade de alunos:", len(nomes_alunos))