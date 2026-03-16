# Exercício 17
import math
area = float(input('Área a ser pintada (m²): '))
litros = area / 6 * 1.1  # 10% de folga
latas = math.ceil(litros / 18)
galoes = math.ceil(litros / 3.6)
custo_latas = latas * 80
custo_galoes = galoes * 25
# Mistura
latas_mistura = int(litros // 18)
resto = litros - (latas_mistura * 18)
galoes_mistura = math.ceil(resto / 3.6)
custo_mistura = latas_mistura * 80 + galoes_mistura * 25
print(f'Só latas: {latas} lata(s), R$ {custo_latas:.2f}')
print(f'Só galões: {galoes} galão(ões), R$ {custo_galoes:.2f}')
print(f'Mistura: {latas_mistura} lata(s) e {galoes_mistura} galão(ões), R$ {custo_mistura:.2f}')
