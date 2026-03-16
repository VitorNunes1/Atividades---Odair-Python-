# Exercício 15
salario_hora = float(input('Salário por hora: '))
horas = float(input('Horas trabalhadas: '))
salario_bruto = salario_hora * horas
ir = salario_bruto * 0.11
inss = salario_bruto * 0.08
sindicato = salario_bruto * 0.05
salario_liquido = salario_bruto - ir - inss - sindicato
print(f'Salário bruto: R$ {salario_bruto:.2f}')
print(f'IR: R$ {ir:.2f}')
print(f'INSS: R$ {inss:.2f}')
print(f'Sindicato: R$ {sindicato:.2f}')
print(f'Salário líquido: R$ {salario_liquido:.2f}')
