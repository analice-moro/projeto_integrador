dia_semana = int(input("Informe o dia da semana (1 para Domingo até 7 para Sábado): "))

match dia_semana:
    case 1:
        print("\nDia selecionado: Domingo")
    case 2:
        print("\nDia selecionado: Segunda-feira")
    case 3:
        print("\nDia selecionado: Terça-feira")
    case 4:
        print("\nDia selecionado: Quarta-feira")
    case 5:
        print("\nDia selecionado: Quinta-feira")
    case 6:
        print("\nDia selecionado: Feira-feira")
    case 7:
        print("\nDia selecionado: Sábado")
    case _:
        print("\nDia inexistente!")