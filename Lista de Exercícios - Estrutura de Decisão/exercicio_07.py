# Exercício 07
# Leia três números e mostre o maior e o menor deles.
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
c = float(input("Digite o terceiro número: "))
maior = max(a, b, c)
menor = min(a, b, c)
print(f"O maior número é: {maior}")
print(f"O menor número é: {menor}")
