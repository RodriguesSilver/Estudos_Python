# Nesse exercício o maior aprendizado foram alguns comandos para digitar mais de uma linha ao mesmo tempo
# Alt + Clique esquerdo: seleciona várias linhas pra escrever concomitantemente.
# Selecionando uma palavra e clicando Ctrl + D, você pode modificar todas palavras iguais.

# Obs: sei do uso das funções prontas, mas optei fazer a lógica pra praticar.

n1 = int(input('Digite o primeiro número: '))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))
menor = None
maior = None

# Descobre o menor:
if n1 <= n2 and n1 <= n3:
    menor = n1
elif n2 <= n1 and n2 <= n3:
    menor = n2
elif n3 <= n1 and n3 <= n2:
    menor = n3

# Descobre o maior:

if n1 >= n2 and n1 >= n3:
    maior = n1
elif n2 >= n1 and n2 >= n3:
    maior = n2
elif n3 >= n1 and n3 >= n2:
    maior = n3

print (f'O menor valor digitado foi {menor}')
print (f'O maior valor digitado foi {maior}')


    




 