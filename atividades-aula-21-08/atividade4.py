print("====== MENU DE OPÇÕES ======")
print("1 - Saldo")
print("2 - Saque")
print("3 - Depósito")
print("4 - PIX")
print("5 - Sair")

opcao = int(input("Informe a opção desejada: "))
saldo = 2000.00

match opcao:
    case 1:
        print("Seu saldo é: R$", saldo)
    case 2:
        valor_saque = float(input("Informe o valor do saque: "))
        saldo_atual = saldo - valor_saque
        print("Seu novo saldo é: R$", saldo_atual)
    case 3:
        valor_deposito = float(input("Informe o valor do depósito: "))
        saldo_atual = saldo + valor_deposito
        print("Seu novo saldo é: R$", saldo_atual)
    case 4:
        valor_pix = float(input("Informe o valor do PIX: "))
        saldo_atual = saldo - valor_pix
        print("Seu novo saldo é: R$", saldo_atual)
    case 5:
        print("Operação encerrada.")
    case _:
        print("Operação inválida")