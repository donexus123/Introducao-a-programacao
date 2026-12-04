def calculo_do_comprimento():
    s1 = input("Digite a primeira palavra: ")
    s2 = input("Digite a segunda palavra: ")

    comprimento1 = len(s1)
    comprimento2 = len(s2)

    if s1 != s2:
        conteudo = "o conteúdo das strings não são iguais"
        if len(s1) == len(s2):
            comprimento = "o comprimento das strings são iguais"
        else:
            comprimento = "o comprimento das strings não são iguais"
    else:
        conteudo = "o conteúdo das strings são iguais"
        comprimento = "o comprimento das strings são iguais"

    return s1,s2,comprimento,conteudo,comprimento1,comprimento2


def main():
    s1, s2, comprimento, conteudo, comprimento1, comprimento2 = calculo_do_comprimento()
    tamanho1 = comprimento1
    tamanho2 = comprimento2

    print("As palavras digitadas foram:", s1, "e", s2)
    print(f"o comprimento da primeira palavra foi {(tamanho1)} e o comprimento da segunda palavra foi {(tamanho2)}")
    print(comprimento)
    print(conteudo)

if (__name__ == "__main__"):
    main()
