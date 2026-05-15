#for i in range(10):
#    print(f'Aluno {i+1}')
#    nota1 = float(input('Informe a nota:'))
#    nota2 = float(input('Informe a nota:'))
#    nota3 = float(input('Informe a nota:'))
#    nota4 = float(input('Informe a nota:'))
#    
#    total = nota1 + nota2 + nota3 + nota4
#    media = total / 4
#    
#    print(f'A média do aluno é: {media:.2f}')

############# Segunda versão ##############

for aluno in range(10):
    print(f'\nAluno {aluno + 1}')

    soma = 0
    for nota in range(4):
        valor_nota = float(input(f'Informe a nota {nota + 1} do aluno:'))
        soma += valor_nota 
    
    media = soma / 4
    print(f'Média do Aluno {aluno + 1}: {media:.2f}')