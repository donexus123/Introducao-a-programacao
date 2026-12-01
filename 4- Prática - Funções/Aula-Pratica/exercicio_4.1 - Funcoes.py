from exercicio_4 import numero_primo

def main():
    numero = int(input("Digite um numero inteiro: "))
    resultado = numero_primo(numero)

    print("O número digitado é primo?", resultado)

if __name__ == "__main__":
    main()
