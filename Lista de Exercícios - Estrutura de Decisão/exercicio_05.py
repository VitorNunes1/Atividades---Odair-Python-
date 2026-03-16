# Exercício 05
# Leitura de duas notas, cálculo da média e apresentação do resultado.

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media == 10:
    print("Aprovado com Excelência")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")
