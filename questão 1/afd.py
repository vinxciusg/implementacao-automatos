# definindo as estruturas do AFD
func_transicao = {} 
estados = []
alfabeto = []
estado_inicial = ''
estados_aceitacao = []

# recebendo os dados
print("Informe o conjunto de estados (ex: q0 q1): ", end="")
estados = input().split()

print("Informe o alfabeto de entrada (ex: a b): ", end="")
alfabeto = input().split()

print("Informe o estado inicial (ex: q0): ", end="")
estado_inicial = input().strip() 

print("Informe os estados de aceitação (ex: q1): ", end="")
estados_aceitacao = input().split()

print("\n--- Defina as funções de transição ---")
print("Dica: Digite '.' se não houver transição.")

for estado in estados:
    for simbolo in alfabeto:
        print(f"Estando em '{estado}' e lendo '{simbolo}' vai para: ", end="")
        proximo_estado = input().strip()

        if proximo_estado == '.':
            func_transicao[(estado, simbolo)] = None
        else:
            func_transicao[(estado, simbolo)] = proximo_estado

# reconhecendo cadeias
print("\nInforme a cadeia a ser verificada: ", end="")
entrada = input()

estado_atual = estado_inicial
erro = False 

print(f"\nIniciando no estado: {estado_atual}")

for simbolo in entrada:
    # Verificamos se o símbolo existe no alfabeto para evitar erro de chave
    if simbolo not in alfabeto:
        print(f"Erro: Símbolo '{simbolo}' não pertence ao alfabeto!")
        erro = True
        break
        
    # Verificamos se a transição existe
    chave = (estado_atual, simbolo)
    if chave in func_transicao and func_transicao[chave] is not None:
        proximo = func_transicao[chave]
        print(f"Leu '{simbolo}' | {estado_atual} -> {proximo}")
        estado_atual = proximo
    else:
        print(f"Travou! Não há transição de '{estado_atual}' com '{simbolo}'.")
        estado_atual = None
        break

# resultado
if estado_atual in estados_aceitacao and estado_atual is not None:
    print("\nRESULTADO: CADEIA ACEITA (O autômato reconheceu a linguagem)")
else:
    print("\nRESULTADO: CADEIA REJEITADA (O autômato não reconheceu)")


