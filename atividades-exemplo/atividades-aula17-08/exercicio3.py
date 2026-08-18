idade_usuario = input("Digite sua idade: ")
altura_usuario = float(input("Digite sua altura: "))
peso_usuario = float(input("Digite seu peso: "))

imc = peso_usuario / (altura_usuario * altura_usuario)

print("Sua idade é:", idade_usuario)
print("Seu IMC é:", imc)

if(imc <= 18.5):
    print("Abaixo do normal")
elif(imc <= 24.9):
    print("Peso normal")
elif(imc <= 29.9):
    print("Excesso de peso")
elif(imc <= 34.9):
    print("Obesidade classe I")
elif(imc <= 39.9):
    print("Obesidade classe II")
elif(imc >= 40.0):
    print("Obesidade classe III")