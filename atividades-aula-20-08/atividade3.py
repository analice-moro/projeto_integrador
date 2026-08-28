preco = float(input("Digite o valor da compra: R$ "))

if(preco >= 1000.00):
    desconto = preco * 0.2
    preco_com_desconto = preco - desconto
    print("Você ganhou um desconto de 20%!")
    print("Valor sem desconto: R$", preco)
    print("valor com desconto: R$", preco_com_desconto)
elif(preco >= 500.00):
    desconto = preco * 0.1
    preco_com_desconto = preco - desconto
    print("Você ganhou um desconto de 10%!")
    print("Valor sem desconto: R$", preco)
    print("valor com desconto: R$", preco_com_desconto)
else:
    print("Valor da compra: R$", preco)