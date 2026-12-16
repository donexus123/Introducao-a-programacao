def main():
    frase = input("Digite uma palavra: ")

    for i in range(1, len(frase) + 1):
        print(frase[:i])


if __name__ == "__main__":
    main()
