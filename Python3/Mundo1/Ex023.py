# No original não existe a validação das entradas mas resolvi implementar nesse exercício.
# Comecei resolvendo o exercício como String, mas isso impossibilitava algumas situações, desenvolvi
# Utilizando fórmulas matemáticas


try:
    num = int(input('Informe um número: '))

    if num > 9999 or num < 0:
        print('Digite um valor entre 0 e 9999')
    
    else:
        uni = num % 10
        dez = num // 10 % 10
        cen = num // 100 % 10
        mil = num // 1000 % 10
        print(f'Unidade: {uni}')
        print(f'Dezena: {dez}')
        print(f'Centena: {cen}')
        print(f'Milhar: {mil}')

except ValueError:
    print('Apenas números são permitidos')
