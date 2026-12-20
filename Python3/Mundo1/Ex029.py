vel = int(input('Qual velocidade você está? '))

if vel > 80:
    mult = (vel - 80) * 7
    print ('\33[31mMULTADO, Você excedeu o limite de 80 Km/h!\33[0m')
    print (f'\33[31mVocê deve pagar uma multa de R${mult}\33[0m')

else:
    print ('Tenha um bom dia! Dirija com Segurança.')


