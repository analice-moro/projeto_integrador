mes = int(input("Informe o mês (1 para Janeiro até 12 para Dezembro): "))

match mes:
    case 1:
        print("\nMês selecionado: Janeiro")
    case 2:
        print("\nMês selecionado: Fevereiro")
    case 3:
        print("\nMês selecionado: Março")
    case 4:
        print("\nMês selecionado: Abril")
    case 5:
        print("\nMês selecionado: Maio")
    case 6:
        print("\nMês selecionado: Junho")
    case 7:
        print("\nMês selecionado: Julho")
    case 8:
        print("\nMês selecionado: Agosto")
    case 9:
        print("\nMês selecionado: Setembro")
    case 10:
        print("\nMês selecionado: Outubro")
    case 11:
        print("\nMês selecionado: Novembro")
    case 12:
        print("\nMês selecionado: Dezembro")
    case _:
        print("\nMês inválido!")