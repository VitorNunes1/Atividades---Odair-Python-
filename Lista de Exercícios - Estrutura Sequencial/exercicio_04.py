# Exercício 04
notas = [float(input(f'Digite a {i+1}ª nota: ')) for i in range(4)]
media = sum(notas) / 4
print(f'A média é: {media}')
