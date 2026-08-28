numeros: list[list[int]] = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print(numeros[0])
print(numeros[0][0])
print(numeros[2][1])
print(numeros[1][1])
print(numeros[1])

numeros[1][0] = 42

print("depois:")
print(numeros[1])

totalLinhas = len(numeros)
print(totalLinhas)

colunas = len(numeros[0])
print(colunas)

for col in range(len(numeros[0])):
    print(numeros[0][col])

for i in range(len(numeros)):
    for j in range(len(numeros[i])):
        print(numeros[i][j])