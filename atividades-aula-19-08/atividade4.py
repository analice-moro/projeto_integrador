saldo = 2000.00
valor_saque = float(input("Informe o valor que deseja sacar: "))

if(valor_saque <= saldo):
    print("Saque autorizado.")
    saldo_restante = saldo - valor_saque
    print("Saldo restante na conta: R$", saldo_restante)
else:
    print("Saldo insuficiente.")
    print("Deseja consultar seu saldo?")