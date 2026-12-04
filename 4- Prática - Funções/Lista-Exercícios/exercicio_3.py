def main():
    cpf = input("Digite seu cpf no formato: xxx.xxx.xxx-xx ").replace(".", "").replace("-", "")

    primeiros_nove = cpf[:9]
    peso = 10
    soma = 0

    for numero in range(9):
        soma += ( int(primeiros_nove[numero]) * (peso) )     
        peso -= 1

    resto = (soma % 11)

    if resto < 2:
        digito = 0
    else:
        digito = (11 - resto)

    dez_numeros = primeiros_nove + str(digito)

    peso = 11
    soma = 0
    for numero in range(10):
        soma += ( int(dez_numeros[numero]) * (peso))
        peso -= 1

    resto = (soma % 11)

    if resto < 2:
        digito2 = 0
    else:
        digito2 = (11 - resto)

    digitos = str(digito) + str(digito2)

    if digitos == cpf[-2:]:
        print("Seu cpf foi validado pelo sistema!")
    else:
        print("Seu cpf está inválido")
   
if (__name__ == "__main__"):
    main()
