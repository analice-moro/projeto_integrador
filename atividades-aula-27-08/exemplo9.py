nomes: list[str] = ["Angelica", "Eliza", "Peggy"]
pesquisa = "Maria"
posicao = -1

for i in range(len(nomes)):
    if (nomes[i] == pesquisa):
        posicao = i

print(posicao)