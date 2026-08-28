contador = 0
soma = 0

while True:
    print("1 - Inserir nota")
    print("2 - Sair")
    opcao = int(input("Digite a opção desejada: "))

    match opcao:
        case 1:
            nota = float(input("Digite a nota do aluno: "))
            soma += nota
            contador += 1

        case 2:
            media = soma / contador
            print("A média das notas é:", media)
            break

        case _:
            print("Opção inválida!")