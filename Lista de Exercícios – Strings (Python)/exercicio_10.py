# 10. Número por extenso
unidades = ["zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove"]
dez_a_dezenove = ["dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove"]
dezena = ["", "dez", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]
num = int(input("Digite um número até 99: "))
if 0 <= num < 10:
    print(unidades[num])
elif 10 <= num < 20:
    print(dez_a_dezenove[num-10])
else:
    dez = num // 10
    uni = num % 10
    if uni == 0:
        print(dezena[dez])
    else:
        print(f"{dezena[dez]} e {unidades[uni]}")
