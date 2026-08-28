valor_produto = float(input("Informe o valor da compra: "))

if(valor_produto >= 200.00):
    print("Você recebeu desconto de 10%!")
    desconto = valor_produto * 0.1
    valor_com_desconto = valor_produto - desconto
    print("Valor da compra sem desconto: R$", valor_produto)
    print("Valor da compra com desconto: R$", valor_com_desconto)
else:
    print("Valor da compra: R$", valor_produto)