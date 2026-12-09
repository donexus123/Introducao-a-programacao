def imprimir_triangulo(n):
    for linha in range(1, n + 1):
        for contador in range(linha):
            print(linha, end=" ")
        print()


def main():
    n = int(input("Digite um número inteiro: "))

    imprimir_triangulo(n)


if __name__ == "__main__":
    main()
