print('''
CLASSIFICAÇÃO DE IDADE:
ADULTO: 18 anos ou mais
ADOLESCENTE: 12 a 17 anos
CRIANÇA: 11 anos
''')

idade = float(input('Informe a sua idade:'))

match idade:
    case i if 0 <= i < 12:
        print('Criança')
    case i if 12 <= i < 18: 
        print('Adolescente')
    case i if i >= 18:
        print('Adulto')
    case _:
        print('Opção inválida!')