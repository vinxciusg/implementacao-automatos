from dataclasses import dataclass

# --------------------------------
# Estrutura de uma regra do APN
# --------------------------------
@dataclass
class Regra:
    estado: str       # estado atual
    simbolo: str      # símbolo de entrada ('' = lambda)
    topo: str         # símbolo que precisa estar no topo da pilha
    novo_estado: str  # próximo estado
    empilha: str      # string que substitui o topo após desempilhar


# --------------------------------
# Implementação da pilha
# --------------------------------
class Pilha:
    def __init__(self, simbolo_inicial):
        self.itens = [simbolo_inicial]

    def topo(self):
        return self.itens[-1] if self.itens else None

    def empilhar(self, simbolos: str):
        # empilha da esquerda pra direita
        # ex: empilha "AZ" => topo final será 'A'
        for c in reversed(simbolos):
            self.itens.append(c)

    def desempilhar(self):
        if self.itens:
            self.itens.pop()

    def copia(self):
        nova = Pilha(self.itens[0] if self.itens else 'Z')
        nova.itens = self.itens.copy()
        return nova


# --------------------------------
# Implementação do APN
# --------------------------------
class APN:
    def __init__(self, estados, alfabeto, alfabeto_pilha,
                 estado_inicial, simbolo_inicial_pilha,
                 estados_finais, regras):
        self.estados = set(estados)
        self.alfabeto = set(alfabeto)
        self.alfabeto_pilha = set(alfabeto_pilha)
        self.inicial = estado_inicial
        self.z0 = simbolo_inicial_pilha
        self.finais = set(estados_finais)
        self.regras = list(regras)

    def aceita(self, cadeia: str) -> bool:
        # configuração = (estado, pilha, resto da cadeia)
        configuracoes = [(self.inicial, Pilha(self.z0), cadeia)]
        visitados = set()  # evita loops infinitos

        while configuracoes:
            estado, pilha, resto = configuracoes.pop()
            topo = pilha.topo()
            chave = (estado, topo, resto)

            if chave in visitados:
                continue
            visitados.add(chave)

            # condição de aceitação: fim da cadeia + estado final
            if resto == "" and estado in self.finais:
                return True

            # tenta aplicar TODAS as regras possíveis
            for r in self.regras:
                if r.estado != estado or r.topo != topo:
                    continue

                # regra lambda
                if r.simbolo == '':
                    novo_resto = resto
                else:
                    # precisa consumir o símbolo correto
                    if not resto or resto[0] != r.simbolo:
                        continue
                    novo_resto = resto[1:]

                nova_pilha = pilha.copia()
                nova_pilha.desempilhar()
                nova_pilha.empilhar(r.empilha)
                configuracoes.append((r.novo_estado, nova_pilha, novo_resto))

        return False


# --------------------------------
# Interface interativa
# --------------------------------
def criar_apn():
    print("=== 1. Definição do APN (interativo) ===")
    estados_lista = input("Estados (ex: q0 q1 qf): ").split()
    alfabeto_lista = input("Alfabeto de entrada (ex: a b): ").split()
    alfabeto_pilha_lista = input("Alfabeto da pilha (ex: A Z): ").split()

    estado_inicial = input("Estado inicial: ").strip()
    simbolo_inicial_pilha = input("Símbolo inicial da pilha (ex: Z): ").strip()
    estados_finais = input("Estados de aceitação (ex: qf): ").split()

    regras = []

    print("\n--- Definição das transições ---")
    print("Formato: novoEstado [simbolosEmpilhados]")
    print("  Ex:  q0 A    (substitui o topo por 'A')")
    print("       q0 AZ   (substitui o topo por 'AZ')")
    print("       q1      (só desempilha)")
    print("Digite '.' se NÃO houver transição.\n")

    for estado in estados_lista:
        # transições consumindo símbolo de entrada
        for simbolo in alfabeto_lista:
            for topo in alfabeto_pilha_lista:
                entrada = input(
                    f"De '{estado}' lendo '{simbolo}' e topo '{topo}': "
                ).strip()
                if entrada == '.':
                    continue
                partes = entrada.split()
                novo = partes[0]
                empilha = partes[1] if len(partes) > 1 else ""
                regras.append(Regra(estado, simbolo, topo, novo, empilha))

        # transições lambda
        for topo in alfabeto_pilha_lista:
            entrada = input(
                f"De '{estado}' com LAMBDA e topo '{topo}': "
            ).strip()
            if entrada == '.':
                continue
            partes = entrada.split()
            novo = partes[0]
            empilha = partes[1] if len(partes) > 1 else ""
            regras.append(Regra(estado, '', topo, novo, empilha))

    return APN(estados_lista, alfabeto_lista, alfabeto_pilha_lista,
               estado_inicial, simbolo_inicial_pilha,
               estados_finais, regras)


def main():
    ap = criar_apn()
    print("\n=== 2. Teste de cadeias ===")
    while True:
        cadeia = input("\nCadeia (ou 'sair'): ").strip()
        if cadeia.lower() == 'sair':
            break
        print("ACEITA" if ap.aceita(cadeia) else "REJEITA")


if __name__ == "__main__":
    main()
