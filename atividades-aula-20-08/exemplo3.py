idade = int(input("Informe a sua idade: "))
possui_autorizacao = input("Possui autorização? (S / N): ").upper()

if(possui_autorizacao == "S" or possui_autorizacao == "N"):
    if(idade >= 16 or possui_autorizacao == "S"):
        print("Acesso permitido")
    else:
        print("Acesso negado")
else:
    print("Resposta inválida!")