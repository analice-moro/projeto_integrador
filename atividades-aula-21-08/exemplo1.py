print("===== MENU DE OPÇÕES =====")
print("1 - Criar novo cadastro")
print("2 - Consultar cadastro")
print("3 - Excluir cadastro\n")

opcao = int(input("Digite a opção desejada: "))

match opcao:
    case 1:
        print("Cadastrar")
    case 2:
        print("Consultar")
    case 3:
        print("Excluir")
    case _:
        print("Opção inválida!")

print("\nPrograma encerrado")