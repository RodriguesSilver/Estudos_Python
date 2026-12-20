sal = float(input('Digite salário do funcionário: R$'))

if sal > 1250:
    print(f'Quem ganhava R${sal} passa a ganhar R${sal*1.10:.2f}.')
else:
    print(f'Quem ganhava R${sal} passa a ganhar R${sal*1.15:.2f}.')