try:
    casa = float(input('Digite o valor da casa: R$').replace(',', '.'))
    qpar = int(input('Em quantas parcelas você quer pagar: '))
    sal = float(input('Digite o seu salário: R$ ').replace(',', '.'))
    ent = float(input('Digite o valor da entrada: R$').replace(',', '.'))

    
    if casa <= 0 or qpar <= 0 or sal <= 0:
        print('\033[31mERROR: Casa, parcelas e salário devem ser maiores que zero.\033[0m')
    elif ent < 0:
        print('\033[31mERROR: A entrada não pode ser negativa.\033[0m')
    elif ent >= casa:
        print('Com esse valor você poderá quitar a casa.')

    else:
        par = (casa - ent) / qpar 

        if par > sal * 0.30:
            print('Seu emprestimo foi \033[31mNEGADO\033[0m')
        else:
            print('Seu emprestimo foi \033[32mAPROVADO\033[0m')

        print(f'Valor da parcela: R${par:.2f} ')

except ValueError:
    print('\033[31mERROR: Digite valores numéricos\033[0m')


