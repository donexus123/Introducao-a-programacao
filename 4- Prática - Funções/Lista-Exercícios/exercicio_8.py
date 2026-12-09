import random


def escolher_palavra(lista_palavras):
    return random.choice(lista_palavras)


def mostrar_palavra(palavra, letras_certas):
    exibicao = ""

    for letra in palavra:
        if letra in letras_certas:
            exibicao += letra + " "
        else:
            exibicao += "_ "

    return exibicao


def jogar_forca(palavra):
    letras_certas = []
    letras_tentadas = []
    erros = 0
    max_erros = 6

    while erros < max_erros:
        letra = input("Digite uma letra: ").upper()

        if len(letra) != 1 or not letra.isalpha():
            print("Digite apenas UMA letra.")
            print()
            continue

        if letra in letras_tentadas:
            print("Você já tentou essa letra!")
            print()
            continue

        letras_tentadas.append(letra)

        if letra in palavra:
            letras_certas.append(letra)
            print("A palavra é:", mostrar_palavra(palavra, letras_certas))

            # verifica se o jogador ganhou
            ganhou = True
            for l in palavra:
                if l not in letras_certas:
                    ganhou = False

            if ganhou:
                return True
        else:
            erros += 1
            print("-> Você errou pela " + str(erros) + "ª vez.")
            if erros < max_erros:
                print("Tente de novo!")

        print()

    return False


def main():
    palavras = ["python", "banana", "computador", "teclado", "janela", "programa"]

    palavra = escolher_palavra(palavras).upper()

    venceu = jogar_forca(palavra)

    print()
    if venceu:
        print("Parabéns! Você acertou a palavra:", palavra)
    else:
        print("Você foi enforcado! A palavra era:", palavra)


if __name__ == "__main__":
    main()
