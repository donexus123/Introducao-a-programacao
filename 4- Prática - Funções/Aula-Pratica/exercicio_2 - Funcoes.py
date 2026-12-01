def potencia_com_operador(n1, n2):
    resultado = n1 ** n2
    return resultado

def potencia_sem_operador(n1, n2):
    resultado = 1

    for i in range(n2):
        resultado = resultado * n1

        return resultado

def main():
    n1 = int(input("Digite o numero da Base: "))
    n2 = int(input("Digite o numero da Expoente: "))

    print("Com operador:", potencia_com_operador(n1, n2))
    print("Sem operador:", potencia_sem_operador(n1, n2))

if (__name__ == "__main__"):
    main()
