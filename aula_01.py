def dados():
    nome = (input("Digite seu nome: "))
    idade = int(input("Digite sua idade: "))
    altura = float(input("Digite sua altura: "))
    peso = float(input("Digite seu peso: "))
    return nome, idade, altura, peso

def peso_ideal(nome, altura):
    peso_ideal_maximo = 25 * (altura ** 2)
    peso_ideal_minimo = 18.5 * (altura ** 2)
    print(f"{nome}, seu peso ideal está entre: {peso_ideal_minimo:.2f} e {peso_ideal_maximo:.2f}")

def imc(nome, altura, peso):
    resultado = peso / (altura ** 2)
    print(f"{nome}, seu IMC é: {resultado:.2f}")
    if resultado < 18.5:
        print("Abaixo do peso")
    elif resultado >= 18.5 and resultado < 25:
        print("Peso normal")
    elif resultado >= 25 and resultado < 30:
        print("Sobrepeso")
    elif resultado >= 30 and resultado < 35:
        print("Obesidade grau I")
    elif resultado >= 35 and resultado < 40:
        print("Obesidade grau II")
    elif resultado >= 40:
        print("Obesidade grau III")
    else:
        print("Error")
          
if __name__=='__main__':
    nome, idade, altura, peso = dados()
    imc(nome, altura, peso)
    peso_ideal(nome, altura)


