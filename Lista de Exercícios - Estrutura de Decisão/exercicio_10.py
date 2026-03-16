# Exercício 10
# Pergunte em que turno você estuda e imprima a mensagem correspondente.
turno = input("Em que turno você estuda? (M/V/N): ").strip().upper()
if turno == 'M':
    print("Bom Dia!")
elif turno == 'V':
    print("Boa Tarde!")
elif turno == 'N':
    print("Boa Noite!")
else:
    print("Valor Inválido!")
