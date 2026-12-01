def dobra(numero):
    resultado = numero * 2
    return resultado

def main():
    valor = int(input("Digite o valor de numero inteiro "))
    resultado = dobra(valor)
    print("O dobro é:", resultado)

if (__name__ == "__main__"):
    main()
