# numero = int(input('Informe o número:'))
# dobro = numero * 2
# triplo = numero * 3
# quadrado = numero ** 2

# print(f'O dobro de {numero} é {dobro}')
# print(f'O triplo de {numero} é {triplo}')
# print(f'O quadrado de {numero} é {quadrado}')

for i in range(5):
    print(f'Operação {i+1}')
    num1 = float(input('Informe um número:'))
    dobro = num1 * 2
    triplo = num1 * 3
    quadrado = num1 ** 2
    print(f'O dobro de {num1} é {dobro}')
    print(f'O triplo de {num1} é {triplo}')
    print(f'O quadrado de {num1} é {quadrado}')