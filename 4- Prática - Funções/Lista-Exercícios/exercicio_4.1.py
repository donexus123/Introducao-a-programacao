frase = input("Digite sua frase ")

caracteres = []

for caractere in frase:
    if caractere != " ":
        caracteres.append(caractere)

nova_frase = "".join(caracteres)

print(f"Sua frase foi {frase}")
print(f"Sua frase sem espaço é: {nova_frase}")
