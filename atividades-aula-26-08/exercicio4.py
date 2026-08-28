compras = []

for i in range(3):
    produto = input("Digite o produto: ")
    compras.append(produto)
    
print("\n===== LISTA DE COMPRAS =====")
print("Produtos:", compras)
print("Quantidade de produtos:", len(compras))
print("Primeiro produto:", compras[0])
print("Último produto:", compras[len(compras) - 1])