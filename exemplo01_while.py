#c = 0
#while c < 5:
#    n = int(input('Informe um número:'))
#    dobro = n * 2
#    triplo = n * 3
#    quadrado = n ** 2
#    print(f'O dobro de {n} é {dobro}')
#    print(f'O triplo de {n} é {triplo}')
#    print(f'O quadrado de {n} é {quadrado}')
#    c += 1

cont = 0
soma = 0
while cont < 5:
    numero = float(input('Informe o númereo;'))
    soma = soma + numero # variável acumuladora
    dobro = numero * 2
    triplo = numero * 3
    quadrado = numero **2
    cont += 1 # cont = cont + 1
print(soma)
print(dobro)
print(triplo)
print(quadrado)