# Exercício 26
# Calcula valor a pagar por combustível com desconto.
tipo = input("Tipo de combustível (A-álcool, G-gasolina): ").strip().upper()
litros = float(input("Quantidade de litros: "))
if tipo == 'A':
    preco_litro = 1.90
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
elif tipo == 'G':
    preco_litro = 2.50
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
else:
    print("Tipo de combustível inválido!")
    exit()
valor_bruto = preco_litro * litros
valor_desconto = valor_bruto * desconto
valor_final = valor_bruto - valor_desconto
print(f"Valor a pagar: R$ {valor_final:.2f}")
