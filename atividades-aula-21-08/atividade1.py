print("====== MENU DE OPÇÕES ======")
print("1 - Cadastro")
print("2 - Consulta")
print("3 - Sair\n")

opcao = int(input("Informe a opção desejada: "))

match opcao:
    case 1:
        print("\nOpção selecionada: Cadastro")
    case 2:
        print("\nOpção selecionada: Consulta")
    case 3:
        print("\nOpção selecionada: Sair")
    case _:
        print("\nOpção inválida!")

print("\nPrograma encerrado")