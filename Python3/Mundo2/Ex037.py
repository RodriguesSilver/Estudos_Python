try:
    num = int(input('Digite um número inteiro: '))

    print("""Escolha uma das bases para conversão:
    [ 1 ] converter para BINÁRIO
    [ 2 ] converter para OCTAL
    [ 3 ] converter para HEXADECIMAL""") 

    menu = int(input('Sua opção: '))

    if menu == 1:
        print(bin(num)[2:])

    elif menu == 2:
        print(oct(num)[2:])

    elif menu == 3:
        print(f"hex(num)[2:]")

    else: 
        print('\033[31mERROR: Digite uma opção válida.\033[m')

except ValueError:
    print('\033[31mERROR: Digite um algarismo válido.\033[m')

