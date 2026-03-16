# Exercício 16
import math
area = float(input('Área a ser pintada (m²): '))
litros = area / 3
latas = math.ceil(litros / 18)
custo = latas * 80
print(f'Você deve comprar {latas} lata(s). Custo: R$ {custo:.2f}')
