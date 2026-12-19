frase = input('Digite uma frase: ').upper().strip()
print(f'Na frase "{frase}", existem {frase.count("A")} As')
print(f'O primeiro A aparece na posição {frase.find("A") + 1}')
print(f'O último A aparece na posição {frase.rfind("A") + 1}')