print("====== SISTEMA DE COMPRA ======")

nome_produto = input("Digite o nome do produto: ")
preco_produto = float(input("Digite o preço do produto: "))
qtd_produto = int(input("Digite a quantidade: "))

total_compra = preco_produto * qtd_produto

print("\nO valor total da compra é: R$", total_compra)