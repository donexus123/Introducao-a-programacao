def main():
    frase = input("Digite uma frase: ")
    nova_frase = "".join(caractere for caractere in frase if caractere != " ")
    
    print(f"Sua frase foi {frase}")
    print(f"Sua frase sem espaço é: {nova_frase}")


if __name__ == "__main__":
    main()
