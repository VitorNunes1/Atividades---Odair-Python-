# 7. Contar espaços e vogais
frase = input("Digite uma frase: ")
vogais = 'aeiouAEIOU'
conta_espacos = frase.count(' ')
conta_vogais = {vogal: frase.count(vogal) for vogal in vogais}
print(f"Espaços: {conta_espacos}")
for v, c in conta_vogais.items():
    if c > 0:
        print(f"Vogal '{v}': {c}")
