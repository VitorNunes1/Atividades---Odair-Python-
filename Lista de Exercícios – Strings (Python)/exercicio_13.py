# 13. Palavra embaralhada
import random
palavra = input("Digite uma palavra: ")
letras = list(palavra)
random.shuffle(letras)
palavra_embaralhada = ''.join(letras)
print(f"Palavra embaralhada: {palavra_embaralhada}")
tentativa = input("Tente adivinhar a palavra: ")
if tentativa == palavra:
    print("Acertou!")
else:
    print(f"Errou! A palavra era: {palavra}")
