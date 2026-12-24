from datetime import date

ano = int(input('Ano de nascimento: '))
atual = date.today().year
idade = atual - ano

print (f'Quem nasceu em {ano} tem {idade} anos em {atual}.')

if idade > 18:
    print(f'Você deveria ter se alistado há {idade - 18} ano(s).')
    print(f'Seu alistamento foi em {ano + 18}.')

elif idade < 18:
    print(f'Você DEVERÁ se alistar em {18 - idade} ano(s)')
    print(f'Seu alistamento será em {ano + 18}')

else:
    print('Você DEVE se alistar ESSE ANO')