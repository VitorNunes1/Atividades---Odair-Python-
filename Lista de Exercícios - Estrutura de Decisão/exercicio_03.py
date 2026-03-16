# Exercício 03
# Verifique se uma letra digitada é "F" ou "M" e escreva o correspondente.

letra = input("Digite uma letra (F ou M): ").strip().upper()

if letra == "F":
    print("Feminino")
elif letra == "M":
    print("Masculino")
else:
    print("Sexo Inválido.")
