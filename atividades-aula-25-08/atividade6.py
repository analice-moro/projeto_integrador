alunos = int(input("Digite a quantidade de alunos: "))
media = 0

for i in range(0, alunos):
    nota = float(input("Digite a nota do aluno: "))
    media += nota

print("A média da turma é:", media / alunos) 