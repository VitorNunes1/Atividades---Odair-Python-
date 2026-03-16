# Exercício 18
# Verifica se uma data é válida.
data = input("Digite uma data (dd/mm/aaaa): ")
dia, mes, ano = map(int, data.split('/'))
valida = True
if ano < 1 or mes < 1 or mes > 12 or dia < 1:
    valida = False
else:
    if mes in [1,3,5,7,8,10,12]:
        if dia > 31:
            valida = False
    elif mes in [4,6,9,11]:
        if dia > 30:
            valida = False
    elif mes == 2:
        if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
            if dia > 29:
                valida = False
        else:
            if dia > 28:
                valida = False
if valida:
    print("Data válida.")
else:
    print("Data inválida.")
