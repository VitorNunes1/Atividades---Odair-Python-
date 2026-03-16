# Exercício 09
# Leia três números e mostre-os em ordem decrescente.
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
c = float(input("Digite o terceiro número: "))
nums = [a, b, c]
nums.sort(reverse=True)
print("Números em ordem decrescente:", nums)
