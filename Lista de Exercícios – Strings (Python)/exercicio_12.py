# 12. Corrigir telefone
telefone = input("Digite o telefone (7 ou 8 dígitos): ")
if len(telefone) == 7:
    telefone = '3' + telefone
print(f"Telefone corrigido: {telefone}")
