from datetime import datetime

nome = 'Eduardo'
sobrenome = 'Silveira'
data_de_nascimento = '06/06/1999'
ano_de_nascimento = int(data_de_nascimento.split('/')[-1])
dia_mes_nascimento = data_de_nascimento[:5]  # Pega 'DD/MM'
hoje = datetime.now()
idade = hoje.year - ano_de_nascimento
if f'{hoje.month:02d}/{hoje.day:02d}' < dia_mes_nascimento:
    idade -= 1
maior_de_idade = idade >= 18
altura_metros = 1.80

print('Nome:', nome)
print('Sobrenome:', sobrenome)
print('Idade:', idade)
print('Ano de Nascimento:', ano_de_nascimento)
print('É maior de idade?', maior_de_idade)
print('Altura em metros:', altura_metros)
