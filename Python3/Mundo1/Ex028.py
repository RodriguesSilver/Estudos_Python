from random import randint
from time import sleep

com = randint(0, 5)
play = int(input('Tente adivinhar o número que eu pensei: '))


print('Vou pensar em um número entre 0 e 5...')
sleep (3)
print('Pronto!!')
sleep(1)

if com == play:
    print ('\33[32mVocê acertou!!\33[0m')

else:
    print ('\33[31mVocê errou!\33[0m')

print (f'Eu escolhi o número {com}')