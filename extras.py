# Criador: João

import random
from guilda import Guilda, Inimigo


# ==========================================
# 1. FUNÇÕES DE SORTE (Dano e Crítico)
# ==========================================

def rolar_dano(base):
    """
    Recebe um valor inteiro 'base' e devolve um dano variado.
    """
    # Exemplo: varia o dano entre (base - 2) e (base + 2)
    dano_calculado = random.randint(base - 2, base + 2)
    
    # Garante que o dano nunca seja menor que 1 (para não curar o inimigo)
    if dano_calculado < 1:
        return 1
    return dano_calculado


def eh_critico():
    """
    Sorteia uma chance de acerto crítico.
    Devolve True (se acertou crítico) ou False (ataque normal).
    """
    # Exemplo: 20% de chance de ser crítico (números de 1 a 20 em um dado de 100)
    sorteio = random.randint(1, 100)
    return sorteio <= 20


# ==========================================
# 2. FUNÇÃO DE SALVAMENTO (Arquivos)
# ==========================================

def salvar(Guilda, arquivo="save_guilda.txt"):
    """
    Recebe o objeto 'guilda' e salva o estado atual em um arquivo de texto.
    """
    with open(arquivo, "w", encoding="utf-8") as f:
        f.write("=== REGISTRO DA GUILDA ===\n")
        
        # Usa o método get_membros() combinado no contrato da classe Guilda
        for membro in Guilda.get_membros():
            # Ao fazer str(membro), o Python chama automaticamente o __str__ do Personagem
            f.write(str(membro) + "\n")
            
    print(f"Jogo salvo com sucesso em '{arquivo}'!")


# ==========================================
# 3. FUNÇÃO DE PLACAR (Resumo da Batalha)
# ==========================================

def placar(Guilda, Inimigo, turnos):
    """
    Exibe no terminal o resumo da partida usando os métodos do contrato.
    """
    print("\n==============================")
    print("       PLACAR DA PARTIDA      ")
    print("==============================")
    print(f"Turnos jogados: {turnos}")
    print(f"Membros vivos: {Guilda.vivos()} de {Guilda.quantos()}")
    print(f"Vida total da guilda: {Guilda.vida_total()}")
    print(f"Vida do inimigo: {Inimigo.get_vida()}")
    
    # Verifica a condição de fim de jogo usando os métodos do contrato
    if Guilda.foi_derrotada():
        print("Resultado: A Guilda foi derrotada!")
    elif not Inimigo.esta_vivo():
        print("Resultado: Vitória! O inimigo caiu!")
    else:
        print("Resultado: Batalha em andamento...")
    print("==============================\n")


# ==========================================
# ÁREA DE TESTES ISOLADOS (Não apague o 'if')
# ==========================================
# Tudo dentro deste 'if' só roda se VOCÊ executar o extras.py diretamente.
# Quando seu colega importar o extras.py no jogo.py, esse bloco é ignorado!
if __name__ == "__main__":
    print("--- Testando rolar_dano(10) ---")
    for i in range(5):
        print(f"Tentativa {i+1}: {rolar_dano(10)}")

    print("\n--- Testando eh_critico() ---")
    for i in range(5):
        print(f"Tentativa {i+1}: {eh_critico()}")
