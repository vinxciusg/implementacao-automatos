from automata.tm.dtm import DTM

def main():
    print("=== MÁQUINA DE TURING (DTM) - AUTOMATA-LIB ===")
    print("Nesta implementação, a biblioteca gerencia a fita infinita.")
    
    # 1. Configuração Básica
    # Estados
    estados = set(input("1. Informe os estados (ex: q0 q1 qaceita): ").split())
    
    # Alfabeto de Entrada (o que vem escrito na fita inicialmente)
    input_symbols = set(input("2. Alfabeto de entrada (ex: 0 1): ").split())
    
    # Alfabeto da Fita (inclui entrada + símbolos auxiliares + branco)
    print("3. Alfabeto da fita (deve incluir os de entrada e o símbolo branco).")
    tape_symbols = set(input("   Ex (0 1 . x y): ").split())
    
    # Símbolo Branco
    blank_symbol = input("4. Qual é o símbolo branco (vazio)? (ex: .): ").strip()
    
    # Estados Inicial e Finais
    inicial = input("5. Estado inicial: ").strip()
    finais = set(input("6. Estados de aceitação: ").split())

    # 2. Definindo as Transições
    # Formato na biblioteca: 
    # { 'q0': { '0': ('q1', '1', 'R') } }
    # Significa: Em q0, lendo '0' -> Vai para q1, Escreve '1', Move para Direita ('R')
    
    print("\n--- Definindo as Transições ---")
    print("Direções: 'L' (Esquerda), 'R' (Direita), 'N' (Não mover)")
    print("Para cada estado e símbolo lido, defina a ação.")
    print("Digite '.' (ponto) se não houver transição (a máquina para/rejeita).")
    
    transicoes = {}
    
    for estado in estados:
        # Pula estados de aceitação (geralmente eles param a máquina)
        if estado in finais:
            continue
            
        transicoes[estado] = {}
        
        for simbolo in tape_symbols:
            print(f"\nEstado atual: '{estado}' | Lendo: '{simbolo}'")
            acao = input("Digite 'prox_estado simbolo_escrita direcao' (ou .): ").strip()
            
            if acao != '.':
                partes = acao.split()
                if len(partes) == 3:
                    prox_estado, escrita, direcao = partes
                    # Validação básica
                    if direcao not in ['L', 'R', 'N']:
                        print("Aviso: Direção deve ser L, R ou N. Usando R por padrão.")
                        direcao = 'R'
                    
                    # Salva na estrutura da biblioteca: (novo_estado, escreve, move)
                    transicoes[estado][simbolo] = (prox_estado, escrita, direcao)
                else:
                    print("ERRO: Formato inválido. A transição foi ignorada.")

    # 3. Criando a Máquina de Turing
    try:
        dtm = DTM(
            states=estados,
            input_symbols=input_symbols,
            tape_symbols=tape_symbols,
            transitions=transicoes,
            initial_state=inicial,
            blank_symbol=blank_symbol,
            final_states=finais
        )
        print("\n Máquina de Turing criada com sucesso!")
    except Exception as e:
        print(f"\n Erro na validação da MT: {e}")
        return

    # 4. Simulação
    print("\n--- Simulação ---")
    while True:
        cadeia = input("\nDigite a cadeia de entrada (ou 'sair'): ")
        if cadeia.lower() == 'sair': break
        
        try:
            # Verifica se aceita (retorna True/False)
            # A biblioteca simula o movimento da cabeça internamente até parar
            aceita = dtm.accepts_input(cadeia)
            
            # Para ficar didático, vamos pegar a configuração final da fita
            # O método .read_input retorna a configuração final se aceitar
            if aceita:
                config_final = dtm.read_input(cadeia)
                print(f"RESULTADO: ACEITA")
                print(f"Estado Final da Fita: {config_final.tape}")
            else:
                print(f"RESULTADO: REJEITA (Travou ou não chegou no estado final)")
                
        except Exception as e:
            # O método read_input lança exceção se rejeitar, então capturamos aqui
            print(f"RESULTADO: REJEITA (Motivo: {e})")

if __name__ == "__main__":
    main()