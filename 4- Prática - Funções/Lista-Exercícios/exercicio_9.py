def main():
    def soma(a, b, c):
        resultado = a + b + c
        return resultado

    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))
    n3 = int(input("Digite o terceiro número: "))

    total = soma(n1, n2, n3)
    print("A soma dos três números é:", total)

if __name__ == "__main__":
    main()
