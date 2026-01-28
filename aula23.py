# operador logico not
# inverte o valor booleano de uma expressão
ativo = False   
if not ativo:
    print('Ativando o sistema...')
    ativo = True

print(ativo)

senha = input('Senha: ')
if not senha:
    senha = 'Sem senha' 
print(senha)

# Avaliação de curto circuito
print(not True)
print(not False)
print(not 0)
print(not 1)
print(not '')
print(not 'Eduardo')
