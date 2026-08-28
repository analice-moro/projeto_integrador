valor_metro = float(input("Digite a distância desejada em metros: "))

print("\n1 - Centímetros")
print("2 - Quilômetros")
print("3 - Milímetros")

unidade_medida = int(input("Digite em qual unidade de medida deseja converter a distância (Ex: 1, 2 ou 3): "))

match unidade_medida:
    case 1:
        valor_centimetro = valor_metro * 100
        print("A distância em centímetros é", valor_centimetro, "cm")

    case 2:
        valor_quilometro = valor_metro / 1000
        print("A distância em quilômetros é", valor_quilometro, "km")

    case 3:
        valor_milimetro = valor_metro * 1000
        print("A distância em milímetros é", valor_milimetro, "mm")

    case _:
        print("Opção inválida!")