import math

# --- CAMADA DE LÓGICA (Só faz conta e devolve valor) ---
# Observe que aqui dentro NÃO TEM input nem print.
# Se der erro (como divisão por zero), retornamos None ou uma mensagem.

def calcular_soma(a, b):
    return a + b

def calcular_subtracao(a, b):
    return a - b

def calcular_multiplicacao(a, b):
    return a * b

def calcular_divisao(a, b):
    if b == 0:
        return None # Proteção contra divisão por zero
    return a / b

def calcular_potencia(a, b):
    return a ** b

def calcular_raiz(a):
    if a < 0:
        return None # Proteção contra raiz de negativo
    return math.sqrt(a)

# --- CAMADA DE INTERFACE (Interage com o usuário) ---

def exibir_menu():
    print("\n" + "="*20)
    print("    CALCULADORA    ")
    print("="*20)
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Potenciação")
    print("6 - Raiz Quadrada")
    print("0 - Sair")
    print("-" * 20)

def ler_dois_numeros():
    """Função auxiliar para pegar 2 números"""
    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        return n1, n2
    except ValueError:
        print("Erro: Por favor, digite apenas números.")
        return 0, 0 # Retorna 0,0 para não quebrar o programa

def ler_um_numero():
    """Função auxiliar para pegar 1 número (para raiz)"""
    try:
        return float(input("Digite o número: "))
    except ValueError:
        print("Erro: Por favor, digite apenas números.")
        return 0

# --- PROGRAMA PRINCIPAL (Gerencia o fluxo) ---

while True:
    exibir_menu()
    
    try:
        opcao = int(input(">>> Escolha uma opção: "))
    except ValueError:
        print("Opção inválida! Digite um número inteiro.")
        continue # Volta para o início do loop

    # Opção de SAÍDA
    if opcao == 0:
        print("Encerrando a calculadora. Até logo!")
        break

    # Lógica para operações com 2 números (1 a 5)
    if opcao in [1, 2, 3, 4, 5]:
        num1, num2 = ler_dois_numeros()
        resultado = 0

        if opcao == 1:
            resultado = calcular_soma(num1, num2)
            sinal = "+"
        elif opcao == 2:
            resultado = calcular_subtracao(num1, num2)
            sinal = "-"
        elif opcao == 3:
            resultado = calcular_multiplicacao(num1, num2)
            sinal = "*"
        elif opcao == 4:
            resultado = calcular_divisao(num1, num2)
            sinal = "/"
        elif opcao == 5:
            resultado = calcular_potencia(num1, num2)
            sinal = "^"

        # Exibição do resultado
        if resultado is None:
            print("Erro: Não é possível dividir por zero.")
        else:
            print(f"Resultado: {num1} {sinal} {num2} = {resultado:.2f}")

    # Lógica para Raiz Quadrada (só precisa de 1 número)
    elif opcao == 6:
        num = ler_um_numero()
        resultado = calcular_raiz(num)
        
        if resultado is None:
            print("Erro: Não existe raiz real de número negativo.")
        else:
            print(f"Resultado: √{num} = {resultado:.2f}")

    else:
        print("Opção inválida. Tente novamente.")