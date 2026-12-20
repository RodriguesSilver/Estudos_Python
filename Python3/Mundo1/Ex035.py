A = float(input('Digite o tamanho do primeiro segmento: '))
B = float(input('Digite o tamanho do segundo segmento: '))
C = float(input('Digite o tamanho do terceiro segmento: ')) 

print("""=====================================================
             ANALISADOR DE TRIANGULOS
=====================================================""")

if A < B + C and B < A + C and C < B + A:
    print ('\33[32mOs segmentos acima PODEM formar um triangulo!\33[0m')
else:
     print ('\33[31mOs segmentos acima NÃO PODEM formar um triangulo!\33[0m')

