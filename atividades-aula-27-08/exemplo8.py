nomes: list[str] = ["Angelica", "Peggy", "Eliza"]

pesquisa = "Peggy"
encontrado = False

for i in range(len(nomes)):
    if(nomes[i] == pesquisa):
        encontrado = True
        print("Encontrado:", pesquisa)