# 8. Palíndromo
texto = input("Digite uma sequência de caracteres: ")
texto_limpo = ''.join(c.lower() for c in texto if c.isalnum())
if texto_limpo == texto_limpo[::-1]:
    print("É um palíndromo.")
else:
    print("Não é um palíndromo.")
