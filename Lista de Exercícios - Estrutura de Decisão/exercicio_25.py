# Exercício 25
# Classifica participação em crime com base em respostas.
respostas = []
respostas.append(input("Telefonou para a vítima? (s/n): ").strip().lower())
respostas.append(input("Esteve no local do crime? (s/n): ").strip().lower())
respostas.append(input("Mora perto da vítima? (s/n): ").strip().lower())
respostas.append(input("Devia para a vítima? (s/n): ").strip().lower())
respostas.append(input("Já trabalhou com a vítima? (s/n): ").strip().lower())
positivas = respostas.count('s')
if positivas == 2:
    print("Suspeita")
elif 3 <= positivas <= 4:
    print("Cúmplice")
elif positivas == 5:
    print("Assassino")
else:
    print("Inocente")
