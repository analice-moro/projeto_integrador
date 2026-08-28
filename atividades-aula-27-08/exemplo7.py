idades: list[int] = [15, 17, 21, 12, 30]

maioresIdade = 0
menoresIdade = 0

for i in range(len(idades)):
    if(idades[i] >= 18):
        maioresIdade += 1
    else:
        menoresIdade += 1

print("Maiores de Idade:", maioresIdade)
print("Menores de Idade:", menoresIdade)