# definindo as estruturas do AFN com lambda
func_transicao = {}          # transições normais: (estado, simbolo) -> [estados]
lambda_transicoes = {}       # transições lambda: estado -> [estados]
estados = []
alfabeto = []
estado_inicial = ''
estados_aceitacao = []

# função para calcular o fecho-lambda (ε-closure)
def fecho_lambda(estados_iniciais):
    pilha = list(estados_iniciais)
    visitados = set(estados_iniciais)

    while pilha:
        estado = pilha.pop()

        if estado in lambda_transicoes:
            for destino in lambda_transicoes[estado]:
                if destino not in visitados:
                    visitados.add(destino)
                    pilha.append(destino)

    return visitados


# recebendo os dados
print("Informe o conjunto de estados (ex: q0 q1 q2): ", end="")
estados = input().split()

print("Informe o alfabeto de entrada (ex: a b): ", end="")
alfabeto = input().split()

print("Informe o estado inicial (ex: q0): ", end="")
estado_inicial = input().strip() 

print("Informe os estados de aceitação (ex: q1 q2): ", end="")
estados_aceitacao = input().split()

print("\n--- Defina as funções de transição (AFN) ---")
print("Dica: você pode digitar vários estados separados por espaço (ex: q1 q2)")
print("Digite '.' se não houver transição.\n")

# transições para cada símbolo do alfabeto
for estado in estados:
    for simbolo in alfabeto:
        print(f"Estando em '{estado}' e lendo '{simbolo}' vai para: ", end="")
        destino = input().strip()

        if destino == '.':
            func_transicao[(estado, simbolo)] = []
        else:
            func_transicao[(estado, simbolo)] = destino.split()

# transições lambda
print("\n--- Defina as transições lambda (ε) ---")
print("Ex: q1 q2  (ou '.' se não houver)")

for estado in estados:
    print(f"Estando em '{estado}' e lendo λ vai para: ", end="")
    destino = input().strip()

    if destino == '.':
        lambda_transicoes[estado] = []
    else:
        lambda_transicoes[estado] = destino.split()

# reconhecendo cadeias
print("\nInforme a cadeia a ser verificada: ", end="")
entrada = input()

# estado inicial inclui fecho-lambda
estados_atuais = fecho_lambda({estado_inicial})

print(f"\nFecho-lambda inicial: {estados_atuais}")

# leitura da cadeia
for simbolo in entrada:

    if simbolo not in alfabeto:
        print(f"Erro: Símbolo '{simbolo}' não pertence ao alfabeto!")
        estados_atuais = set()
        break

    novos = set()

    print(f"\nLendo símbolo: '{simbolo}'")

    for estado in estados_atuais:
        chave = (estado, simbolo)

        if chave in func_transicao:
            destinos = func_transicao[chave]
            if destinos:
                print(f"  {estado} --{simbolo}--> {destinos}")
                novos.update(destinos)

    # aplicar fecho-lambda após os movimentos
    estados_atuais = fecho_lambda(novos)

    print(f"Estados atuais possíveis após λ-fecho: {estados_atuais}")

# resultado final
if any(estado in estados_aceitacao for estado in estados_atuais):
    print("\nRESULTADO: CADEIA ACEITA (O AFN reconheceu a linguagem)")
else:
    print("\nRESULTADO: CADEIA REJEITADA (O AFN não reconheceu)")
