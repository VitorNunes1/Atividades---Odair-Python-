# Exercício 14
peso = float(input('Peso de peixes (kg): '))
excesso = max(0, peso - 50)
multa = excesso * 4
print(f'Excesso: {excesso} kg')
print(f'Multa: R$ {multa:.2f}')
