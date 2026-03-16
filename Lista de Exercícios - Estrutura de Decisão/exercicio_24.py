# Exercício 24
# Calcula operação entre dois números e informa características do resultado.
a = float(input("Digite o primeiro número: "))
b = float(input("Digite o segundo número: "))
print("Escolha a operação:")
print("1 - Soma\n2 - Subtração\n3 - Multiplicação\n4 - Divisão")
op = input("Opção: ")
if op == '1':
    res = a + b
    op_nome = 'Soma'
elif op == '2':
    res = a - b
    op_nome = 'Subtração'
elif op == '3':
    res = a * b
    op_nome = 'Multiplicação'
elif op == '4':
    if b == 0:
        print("Divisão por zero!")
        exit()
    res = a / b
    op_nome = 'Divisão'
else:
    print("Operação inválida!")
    exit()
print(f"Resultado da {op_nome}: {res}")
if res % 2 == 0:
    print("Par")
else:
    print("Ímpar")
if res > 0:
    print("Positivo")
elif res < 0:
    print("Negativo")
else:
    print("Zero")
if res == int(res):
    print("Inteiro")
else:
    print("Decimal")
