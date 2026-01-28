"""
Fatiamento de strings
 012345678
 Olá mundo
-987654321
Fatiamento [i:f:p] [::]
    i - início (inclusivo)
    f - fim (exclusivo)
    p - passo (pula de p em p)
Obs.: a função len retorna a qtd 
de caracteres da str
"""
variavel = 'Olá mundo'
print(variavel[5])      # Pega o caractere da posição 5
print(variavel[::-1])    # Inverte a string
print(variavel[4:8])    # Pega do índice 4 ao 7
print(variavel[0:9:2])  # Pega do índice 0 ao 8, de 2 em 2
print(variavel[3])      # Pega o caractere da posição 3