# 14. Leet Speak
leet = {'a':'4','e':'3','i':'1','o':'0','t':'7','s':'5','A':'4','E':'3','I':'1','O':'0','T':'7','S':'5'}
texto = input("Digite um texto: ")
texto_leet = ''.join(leet.get(c, c) for c in texto)
print(texto_leet)
