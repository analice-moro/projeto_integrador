nome_funcionario = input("Digite o nome do funcionário: ")
salario_base = float(input("Digite o valor do salário base: "))
valor_bonus = float(input("Digite o valor do bônus: "))

salario_total = salario_base + valor_bonus

print("\n************************************")
print("Nome do funcionário:", nome_funcionario)
print("Salário final: R$", salario_total)

# bônus como porcentagem:
# valor_bonus = salario_base * 0.075