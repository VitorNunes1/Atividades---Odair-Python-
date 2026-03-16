# Exercício 12
# Folha de pagamento com descontos e FGTS.
valor_hora = float(input("Valor da hora: R$ "))
horas = float(input("Horas trabalhadas no mês: "))
salario_bruto = valor_hora * horas
if salario_bruto <= 900:
    ir = 0
    ir_percent = 0
elif salario_bruto <= 1500:
    ir = salario_bruto * 0.05
    ir_percent = 5
elif salario_bruto <= 2500:
    ir = salario_bruto * 0.10
    ir_percent = 10
else:
    ir = salario_bruto * 0.20
    ir_percent = 20
inss = salario_bruto * 0.10
fgts = salario_bruto * 0.11
sindicato = salario_bruto * 0.03
total_descontos = ir + inss + sindicato
salario_liquido = salario_bruto - total_descontos
print(f"Salário Bruto: ({valor_hora} * {horas}) : R$ {salario_bruto:.2f}")
print(f"(-) IR ({ir_percent}%) : R$ {ir:.2f}")
print(f"(-) INSS (10%) : R$ {inss:.2f}")
print(f"(-) Sindicato (3%) : R$ {sindicato:.2f}")
print(f"FGTS (11%) : R$ {fgts:.2f}")
print(f"Total de descontos : R$ {total_descontos:.2f}")
print(f"Salário Líquido : R$ {salario_liquido:.2f}")
