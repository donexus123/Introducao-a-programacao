def media_numeros(numeros):

    media = sum(numeros) / len(numeros)

    return media

def main():
    lista = []
    entrada = input("Digite a lista de numeros, separando-os por virgula: ").split(",")

    for caractere in entrada:
        numero = float(caractere)
        lista.append(numero)
            

    resultado = media_numeros(lista)

    print("A média é", resultado)


if __name__ == "__main__":
    main()
