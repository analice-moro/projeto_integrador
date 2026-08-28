nomes: list[str] = ["Angelica", "Eliza", "Peggy", "Maria", "Aaron", "Eliza"]
pesquisa = "Aaron"

for i in range(len(nomes)):
    if (nomes[i] == pesquisa):
        posicao = i
        print(posicao)
        break