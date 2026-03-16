# 11. Jogo da Forca
import random
palavras = ["python", "programa", "computador", "desenvolvedor", "teclado"]
palavra = random.choice(palavras)
letras_descobertas = ['_' for _ in palavra]
tentativas = 6
usadas = set()
while tentativas > 0 and '_' in letras_descobertas:
    print(' '.join(letras_descobertas))
    print(f"Tentativas restantes: {tentativas}")
    letra = input("Digite uma letra: ").lower()
    if letra in usadas:
        print("Você já tentou essa letra.")
        continue
    usadas.add(letra)
    if letra in palavra:
        for i, l in enumerate(palavra):
            if l == letra:
                letras_descobertas[i] = letra
    else:
        tentativas -= 1
if '_' not in letras_descobertas:
    print(f"Parabéns! Você acertou: {palavra}")
else:
    print(f"Você perdeu! A palavra era: {palavra}")
