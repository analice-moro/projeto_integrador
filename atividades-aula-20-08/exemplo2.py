idade = int(input("Informe a sua idade: "))
possui_ingresso = input("Possui ingresso? (Responda com S ou N) ").upper()

if(possui_ingresso == "S" or possui_ingresso == "N"):
    if(idade >= 12 and possui_ingresso == "Sim"):
        print("Entrada liberada")
    else:
        print("Entrada não liberada")
else:
    print("Resposta inválida!")