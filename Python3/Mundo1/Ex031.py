
dist = int(input('Qual distância da viagem em Kms? '))
print(f'Você está prestes a começar uma viagem de {dist} Km.')
if dist <= 200:
    print(f'E o preço da passagem será de R$ {dist*0.50:.2f}')

else: 
    print(f'E o preço da passagem será de R$ {dist*0.45:.2f}')
