from automata.fa.nfa import NFA
from automata.fa.dfa import DFA

from automata.fa.nfa import NFA

def criar_afn():
    print("--- 1. Definição do AFN ---")

    # Lista para manter ordem na hora de perguntar
    estados_lista = input("Estados (ex: q0 q1): ").split()
    # Conjunto para passar para o NFA (o que a lib espera)
    estados = set(estados_lista)

    alfabeto_lista = input("Alfabeto (ex: 0 1): ").split()
    alfabeto = set(alfabeto_lista)

    inicial = input("Estado inicial: ").strip()

    finais = set(input("Estados de aceitação: ").split())

    transicoes = {}
    print("Transições (separar múltiplos por espaço, '.' para vazio):")

    # usamos estados_lista e alfabeto_lista só pra ordem ficar fixa
    for estado in estados_lista:
        transicoes[estado] = {}

        for simbolo in alfabeto_lista:
            d = input(f"De '{estado}' com '{simbolo}': ").strip()
            if d != '.':
                transicoes[estado][simbolo] = set(d.split())

        # lambda (epsilon) é representado por string vazia '' na automata-lib
        l = input(f"De '{estado}' com 'lambda': ").strip()
        if l != '.':
            transicoes[estado][''] = set(l.split())

    # Aqui passamos conjuntos para o NFA
    return NFA(
        states=estados,
        input_symbols=alfabeto,
        transitions=transicoes,
        initial_state=inicial,
        final_states=finais
    )

def main():
    # 1. Cria o AFN
    try:
        meu_nfa = criar_afn()
    except Exception as e:
        print(f"Erro ao criar AFN: {e}")
        return

    # 2. Converte (Seguindo a documentação)
    print("\n--- 2. Conversão (DFA.from_nfa) ---")
    try:
        
        meu_dfa = DFA.from_nfa(meu_nfa)
        
        print("Conversão realizada!")
        print(f"Novo AFD tem {len(meu_dfa.states)} estados.")
    except Exception as e:
        print(f"Erro na conversão: {e}")
        return

    # 3. Prova Real
    print("\n--- 3. Teste de Equivalência ---")
    while True:
        cadeia = input("\nCadeia (ou 'sair'): ")
        if cadeia.lower() == 'sair': break
        
        res_nfa = meu_nfa.accepts_input(cadeia)
        res_dfa = meu_dfa.accepts_input(cadeia)
        
        print(f"AFN: {'ACEITA' if res_nfa else 'REJEITA'}")
        print(f"AFD: {'ACEITA' if res_dfa else 'REJEITA'}")
        
        if res_nfa == res_dfa:
            print(">> SUCESSO: Resultados iguais.")
        else:
            print(">> ERRO: Resultados divergentes!")

if __name__ == "__main__":
    main()