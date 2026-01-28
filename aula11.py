# precedencia de operadores
# ordem de precedência dos operadores em Python
# 1. ()
# 2. **
# 3. *, /, //, %
# 4. +, -
# operadores com a mesma precedência são avaliados
# da esquerda para a direita
expressao1 = 10 + 5 * 2  # multiplicação antes da adição
print('Expressão 1:', expressao1)   
expressao2 = (10 + 5) * 2  # parênteses alteram a precedência
print('Expressão 2:', expressao2)
expressao3 = 10 + 5 * 2 ** 2  # exponenciação antes da multiplicação
print('Expressão 3:', expressao3)
expressao4 = (10 + 5 * 2) ** 2  # parênteses alteram a precedência
print('Expressão 4:', expressao4)
expressao5 = 10 / 2 + 3 * 2 - 1  # da esquerda para a direita
print('Expressão 5:', expressao5)
expressao6 = 10 / (2 + 3) * (2 - 1)  # parênteses alteram a precedência
print('Expressão 6:', expressao6)
