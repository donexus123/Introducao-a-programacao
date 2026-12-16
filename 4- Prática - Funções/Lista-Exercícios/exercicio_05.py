def contar_caracteres(frase):
    ocorrencias = {}

    for caractere in frase:
        if caractere in ocorrencias:
            ocorrencias[caractere] += 1
        else:
            ocorrencias[caractere] = 1

    return ocorrencias


def main():
    frase = input("Digite uma frase: ")

    resultado = contar_caracteres(frase)

    print(resultado)


if __name__ == "__main__":
    main()
