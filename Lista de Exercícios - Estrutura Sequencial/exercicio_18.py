# Exercício 18
tamanho = float(input('Tamanho do arquivo (MB): '))
velocidade = float(input('Velocidade da internet (Mbps): '))
tempo_seg = (tamanho * 8) / velocidade
minutos = int(tempo_seg // 60)
segundos = int(tempo_seg % 60)
print(f'Tempo aproximado de download: {minutos} min {segundos} s')
