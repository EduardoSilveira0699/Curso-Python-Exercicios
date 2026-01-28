"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""


try :
    numero = int(input('digite um numero inteiro:'))
    par = numero % 2 == 0

    if par:
        print(f'{numero} é par')
    else:
        print(f'{numero} é impar')

except ValueError:
    print('isso não é um número inteiro')

"""
Faça um programa que pergunte a hora ao usuário e, baseando-se no horário 
descrito, exiba a saudação apropriada. Ex. 
Bom dia 0-11, Boa tarde 12-17 e Boa noite 18-23.
"""
try: 
    hora = int(input('que horas são?'))
    if 0 <= hora <= 11:
        print('bom dia')
    elif 12 <= hora <= 17:
        print('boa tarde')
    elif 18 <= hora <= 24:
        print('boa noite')
    else:
        print('por favor, digite uma hora válida entre 0 e 24')

except ValueError:
    print('por favor, digite a hora em números inteiros')


"""
Faça um programa que peça o primeiro nome do usuário. Se o nome tiver 4 letras ou 
menos escreva "Seu nome é curto"; se tiver entre 5 e 6 letras, escreva 
"Seu nome é normal"; maior que 6 escreva "Seu nome é muito grande". 
"""
try: 
    nome = input('qual é o seu nome?')
    tamanho = len(nome)
    if tamanho <= 4:
        print('seu nome é curto')
    elif 5 <= tamanho <= 6:
        print('seu nome é normal')
    else:
        print('seu nome é muito grande')

except ValueError:
    print('por favor, digite um nome válido')











