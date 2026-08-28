peso = float(input("Informe seu peso: "))
altura = float(input("Informe sua altura: "))

imc = peso / (altura**2)

print("\n===== CALCULADORA DE IMC =====")
print("Seu IMC é:", imc)

if(imc >= 30):
    print("Resultado: Obesidade")
elif(imc >= 25):
    print("Resultado: Sobrepeso")
elif(imc >= 18.5):
    print("Resultado: Peso ideal")
else:
    print("Resultado: Abaixo do peso")