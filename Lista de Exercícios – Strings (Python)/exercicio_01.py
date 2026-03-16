# 1. Tamanho de strings
str1 = input("Digite a primeira string: ")
str2 = input("Digite a segunda string: ")
print(f"String 1: '{str1}' (tamanho: {len(str1)})")
print(f"String 2: '{str2}' (tamanho: {len(str2)})")
if len(str1) == len(str2):
    print("As strings têm o mesmo tamanho.")
else:
    print("As strings têm tamanhos diferentes.")
if str1 == str2:
    print("O conteúdo das strings é igual.")
else:
    print("O conteúdo das strings é diferente.")
