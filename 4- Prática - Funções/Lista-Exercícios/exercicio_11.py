def contar_digitos(numero):
    if numero < 0:
        numero = -numero

    if numero == 0:
        return 1

    quantidade = 0

    while numero > 0:
        numero = numero // 10
        quantidade += 1

    return quantidade


def main():
    n = int(input("Digite um número inteiro: "))

    resultado = contar_digitos(n)

    print("Quantidade de dígitos:", resultado)


if __name__ == "__main__":
    main()
