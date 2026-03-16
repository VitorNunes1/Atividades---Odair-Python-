# Exercício 13
# Leia um número e exiba o dia correspondente da semana.
dia = int(input("Digite um número (1-7): "))
dias_semana = {
    1: "Domingo",
    2: "Segunda",
    3: "Terça",
    4: "Quarta",
    5: "Quinta",
    6: "Sexta",
    7: "Sábado"
}
print(dias_semana.get(dia, "Valor inválido"))
