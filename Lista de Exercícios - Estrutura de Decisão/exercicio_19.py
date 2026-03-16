# Exercício 19
# Lê um número menor que 1000 e mostra centenas, dezenas e unidades.
num = int(input("Digite um número inteiro menor que 1000: "))
if num >= 1000 or num < 0:
    print("Número inválido!")
else:
    c = num // 100
    d = (num % 100) // 10
    u = num % 10
    partes = []
    if c > 0:
        partes.append(f"{c} centena" + ("s" if c > 1 else ""))
    if d > 0:
        partes.append(f"{d} dezena" + ("s" if d > 1 else ""))
    if u > 0:
        partes.append(f"{u} unidade" + ("s" if u > 1 else ""))
    if len(partes) > 1:
        print(", ".join(partes[:-1]) + " e " + partes[-1])
    else:
        print(partes[0])
