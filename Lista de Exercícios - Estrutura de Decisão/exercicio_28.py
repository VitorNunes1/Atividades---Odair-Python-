# Exercício 28
# Promoção de carnes com desconto no cartão Tabajara.
tipo = input("Tipo de carne (F-File Duplo, A-Alcatra, P-Picanha): ").strip().upper()
kg = float(input("Quantidade (kg): "))
cartao = input("Pagamento com cartão Tabajara? (s/n): ").strip().lower()
if tipo == 'F':
    preco = 4.90 if kg <= 5 else 5.80
    carne_nome = 'File Duplo'
elif tipo == 'A':
    preco = 5.90 if kg <= 5 else 6.80
    carne_nome = 'Alcatra'
elif tipo == 'P':
    preco = 6.90 if kg <= 5 else 7.80
    carne_nome = 'Picanha'
else:
    print("Tipo de carne inválido!")
    exit()
total = preco * kg
desconto = total * 0.05 if cartao == 's' else 0
final = total - desconto
print("Cupom Fiscal:")
print(f"Tipo de carne: {carne_nome}")
print(f"Quantidade: {kg} kg")
print(f"Preço total: R$ {total:.2f}")
print(f"Tipo de pagamento: {'Cartão Tabajara' if cartao == 's' else 'Outro'}")
print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"Valor a pagar: R$ {final:.2f}")
