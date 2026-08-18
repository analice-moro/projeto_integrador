print("====== CALCULADORA DE MÉDIA ======")

nome_aluno = input("Digite seu nome: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("\nA sua média é:", media)

if(media >= 6.0):
    print("Situação: Aprovado(a)")
elif(media >=5.0):
    print("Situação: Em recuperação")
else:
    print("Situação: Reprovado(a)")