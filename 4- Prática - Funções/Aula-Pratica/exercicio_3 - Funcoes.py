def maior_numero(lista):
    maior = lista[0]

    for numero in lista:
        if numero > maior:
            maior = numero

    return maior


def main():
    numeros = input("Digite os números separados por vírgula: ").split(",")

    numeros = [int(numero) for numero in numeros]

    resultado = maior_numero(numeros)

    print("O maior numero é:", resultado)

if (__name__ == "__main__"):
    main()
