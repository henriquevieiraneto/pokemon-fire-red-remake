# combat.py
import random
from data import Move, Pokemon

class Batalha:
    def __init__(self, meu_pkmn, inimigo):
        self.meu_pkmn = meu_pkmn
        self.inimigo = inimigo
        self.log = f"O que {meu_pkmn.nome} deve fazer?"
        self.fase = "ESCOLHA"  # ESCOLHA, ANIMACAO, VITORIA, DERROTA
        self.vitoria = False

    def calcular_dano(self, atacante, defensor, move):
        # Fórmula Base Fire Red
        nivel = atacante.level
        A = atacante.atk if move.categoria == "Fisico" else atacante.sp_atk
        D = defensor.deff if move.categoria == "Fisico" else defensor.sp_def

        # Multiplicador de Tipo (simplificado)
        mult = 1.0
        if move.tipo == "Fogo" and defensor.tipo == "Grama":
            mult = 2.0
        if move.tipo == "Agua" and defensor.tipo == "Fogo":
            mult = 2.0
        if move.tipo == "Grama" and defensor.tipo == "Agua":
            mult = 2.0

        dano = int(((((2 * nivel / 5 + 2) * move.poder * A / D) / 50) + 2) * mult)
        return max(1, dano)

    def executar_ataque(self, atacante, defensor, move_idx):
        move = atacante.moves[move_idx]
        if move.pp <= 0:
            self.log = f"{atacante.nome} não tem PP para {move.nome}!"
            return False
        move.pp -= 1
        dano = self.calcular_dano(atacante, defensor, move)
        defensor.hp = max(0, defensor.hp - dano)
        self.log = f"{atacante.nome} usou {move.nome} e causou {dano} de dano!"
        return True

    def executar_turno_player(self, indice_move):
        if indice_move >= len(self.meu_pkmn.moves):
            self.log = "Movimento inválido!"
            return

        # Ordem baseada na velocidade
        if self.meu_pkmn.speed >= self.inimigo.speed:
            # Jogador ataca primeiro
            sucesso = self.executar_ataque(self.meu_pkmn, self.inimigo, indice_move)
            if not sucesso:
                self.fase = "ESCOLHA"
                return
            if self.inimigo.hp <= 0:
                self.fase = "VITORIA"
                self.vitoria = True
                return
            self.executar_turno_inimigo()
        else:
            # Inimigo ataca primeiro
            self.executar_turno_inimigo()
            if self.meu_pkmn.hp <= 0:
                return
            sucesso = self.executar_ataque(self.meu_pkmn, self.inimigo, indice_move)
            if not sucesso:
                self.fase = "ESCOLHA"
                return
            if self.inimigo.hp <= 0:
                self.fase = "VITORIA"
                self.vitoria = True
                return

        self.fase = "ESCOLHA"

    def executar_turno_inimigo(self):
        move_idx = random.randint(0, len(self.inimigo.moves) - 1)
        self.executar_ataque(self.inimigo, self.meu_pkmn, move_idx)
        if self.meu_pkmn.hp <= 0:
            self.fase = "DERROTA"