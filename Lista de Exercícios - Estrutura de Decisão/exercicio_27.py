# Exercício 27
# Calcula valor a pagar por morangos e maçãs com desconto.
morango_kg = float(input("Kg de morango: "))
maca_kg = float(input("Kg de maçã: "))
if morango_kg <= 5:
    preco_morango = 2.50
else:
    preco_morango = 2.20
if maca_kg <= 5:
    preco_maca = 1.80
else:
    preco_maca = 1.50
valor_morango = morango_kg * preco_morango
valor_maca = maca_kg * preco_maca
valor_total = valor_morango + valor_maca
if morango_kg + maca_kg > 8 or valor_total > 25:
    valor_total *= 0.9
print(f"Valor a pagar: R$ {valor_total:.2f}")
