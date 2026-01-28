# Operadores in (Entre, esta entre) 
# e not in (nao entre, nao esta entre)
# Strings são iteráveis
#  0 1 2 3 4 5
#  E d u a r d o
# -6-5-4-3-2-1
# nome = 'Eduardo'
# print(nome[2])
# print(nome[-4])
# print('Edu' in nome)
# print('zero' in nome)
# print(10 * '-')
# print('Edu' not in nome)
# print('zero' not in nome)

nome = input('Digite seu nome: ')
encontrar = input('Digite o que deseja encontrar: ')

if encontrar in nome:
    print(f'{encontrar} está em {nome}')
else:
    print(f'{encontrar} não está em {nome}')