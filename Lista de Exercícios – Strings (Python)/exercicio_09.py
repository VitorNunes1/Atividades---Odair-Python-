# 9. Verificação de CPF
def validar_cpf(cpf):
    cpf = ''.join(filter(str.isdigit, cpf))
    if len(cpf) != 11 or cpf == cpf[0]*11:
        return False
    for i in [9, 10]:
        soma = sum(int(cpf[num]) * ((i+1) - num) for num in range(0, i))
        digito = ((soma * 10) % 11) % 10
        if digito != int(cpf[i]):
            return False
    return True
cpf = input("Digite o CPF (xxx.xxx.xxx-xx): ")
if validar_cpf(cpf):
    print("CPF válido.")
else:
    print("CPF inválido.")
