print("****** CALCULADORA DE SALÁRIO ******")

nome_funcionario = input("Digite o nome do funcionário: ")
salario_base = float(input("Digite o valor do salário base: "))
hora_extra = float(input("Digite a quantidade de horas extra: "))
valor_desconto = float(input("Digite o valor do desconto: "))

valor_extra = hora_extra * 10.90
salario_final = salario_base + valor_extra - valor_desconto

print("\nO salário final do(a) funcionário(a)", nome_funcionario, "é R$", salario_final)