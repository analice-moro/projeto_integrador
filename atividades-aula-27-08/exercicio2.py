produtos = ["Caneta", "Papel", "Tinta", "Pincel", "Borracha"]

print(f"{'Nº de Item'.ljust(10)} | Produto")
for i in range(len(produtos)):
    print(f"{i} | {produtos[i]}")

print("Total de produtos:", len(produtos))