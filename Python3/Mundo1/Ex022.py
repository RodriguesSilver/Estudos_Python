nome = input('Digite seu nome: ')
print ('Analisando seu nome...')
print (f'Seu nome em letras maiúsculas: {nome.upper()}')
print (f'Seu nome em letras minúsculas: {nome.lower()}')
print (f'Seu nome tem {len(nome.replace(' ', ''))} letras')
print (f'Seu primeiro nome é {nome.split()[0]} e ele possui {len(nome.split()[0])} letras')

# No primeiro código eu tentei solucionar o problema de contar os caracteres vazios criando uma
# variável chamada 'espacos' que usaria o método .count para contar os espaços e subtrair do len
# pensando numa maneira de resolver isso, utilizei o método replace que evita alguns casos indesejados
# e economzia uma variável.
