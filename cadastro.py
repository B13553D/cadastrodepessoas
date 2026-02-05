from time import sleep

idades = []
genero = []
maiores = 0
homens = 0
mulheres20 = 0
pessoas = 0

print(
    '\nBem-vindo a programa de cadastro de pessoas!\n'
    'Insira os dados correspondentes para prosseguir\n'
    )
sleep(1)

print('--> CADASTRO DE PESSOAS <--')
while True:
    print('')
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).strip().upper()
    if sexo not in ('M', 'F'):
        print('Por favor, insira os dados da forma correta.')
        continue
    pessoas += 1
    idades.append(idade)
    genero.append(sexo)
    sleep(0.5)
    continuar = str(input('Você deseja continuar? [S/N] > ')).strip().upper()
    sleep(0.5)
    if idade >= 18:
        maiores += 1
    if sexo == 'M':
        homens += 1
    if idade < 20 and sexo == 'F':
        mulheres20 += 1
    if continuar in ('S'):
        continue
    elif continuar in ('N'):
        break
    else:
        print('\nPor favor, digite apenas [S/N]')
        continuar = str(input('Você deseja continuar? [S/N] >')).strip().upper()
        if continuar in ('N'):
            break

print(
    '\nO programa de cadastro foi encerrado.\n'
    'Segue abaixo os dados baseados nas informações fornecidas:\n\n'
    f'A quantidade de pessoas cadastradas foi de {pessoas} pessoas\n'
    f'A quantidade de pessoas maiores de idade é {maiores}\n'
    f'A quantidade de pessoas do gênero (HOMEM) é de {homens}\n'
    f'A quantidade de pessoas do gênero (MULHER) abaixo dos 20 anos é de {mulheres20}\n'
    '\nObrigado por utilizar o programa! :)'
)