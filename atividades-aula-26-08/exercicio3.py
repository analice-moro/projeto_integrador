numeros = []

for i in range(5):
    num = float(input("Digite um número: "))
    numeros.append(num)

print("Primeiro número:", numeros[0])
print("Índice 3:", numeros[3])
print("Último número:", numeros[len(numeros) - 1])
print("Quantidade de números:", len(numeros))

numeros[1] = float(input("Digite um número para substituir: "))

print("Lista:", numeros)