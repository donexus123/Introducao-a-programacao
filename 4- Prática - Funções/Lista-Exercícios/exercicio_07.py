def numeros (num):
    unidades = ["um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove"]
    dez_a_dezenove = ["dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove"]
    dezenas = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]
    if num < 10:
        return unidades[num - 1]
    elif num < 20:
        return dez_a_dezenove[num - 10]
    else:
        dezena = num // 10
        unidade = num % 10
        if unidade == 0:
            return dezenas[dezena]
        else:
            return dezenas[dezena] + " e " + unidades[unidade -1]

def main():
    numero = int(input("digite um numero entre 1 e 99: "))
    if numero < 1 or numero > 99:
        print("Número inválido. Tente novamente.")
    else:
        print(f"O número {numero} por extenso é {numeros(numero)}.")

if __name__ == "__main__":
    main()
