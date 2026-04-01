# main.py
import pygame
import sys
import os
from data import gerar_pokemon
from combat import Batalha

# --- CONFIGURAÇÕES DE TELA (960x540) ---
LARGURA, ALTURA = 960, 540
FPS = 60

# Cores da Interface
BRANCO       = (255, 255, 255)
PRETO        = (33, 33, 33)
VERDE_HP     = (88, 208, 128)
AMARELO_HP   = (248, 224, 56)
VERMELHO_HP  = (248, 88, 56)
AZUL_BARRA   = (64, 88, 144)
BEGE_HUD     = (248, 248, 216)

class Jogo:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("Pokémon Natureza HD")
        self.clock = pygame.time.Clock()
        
        self.fonte_nome = pygame.font.SysFont("Arial", 20, bold=True)
        self.fonte_msg = pygame.font.SysFont("Arial", 26)

        self.sprites = {}
        self.carregar_assets()
        
        # Inicia a batalha com os dados do data.py
        self.player = gerar_pokemon("Charmander", 5)
        self.inimigo = gerar_pokemon("Bulbasaur", 5)
        self.batalha = Batalha(self.player, self.inimigo)
        self.log = self.batalha.log
        self.estado = self.batalha.fase

    def carregar_assets(self):
        # 1. Carregar Cenário de Fundo
        try:
            caminho_mapa = os.path.join("assets", "maps", "batalhanatureza.png")
            fundo_raw = pygame.image.load(caminho_mapa).convert()
            self.fundo = pygame.transform.scale(fundo_raw, (LARGURA, ALTURA))
        except:
            self.fundo = pygame.Surface((LARGURA, ALTURA))
            self.fundo.fill((100, 200, 100))

        # 2. Carregar Sprites dos Pokémons
        pkmns = ["bulbasaur", "ivysaur", "venusaur", "charmander", "charmeleon", "charizard", "squirtle", "wartortle", "blastoise"]
        for nome in pkmns:
            img = None
            for ext in [".png", ".jpg"]:
                caminho = f"assets/sprites/{nome}{ext}"
                if os.path.exists(caminho):
                    img = pygame.image.load(caminho).convert_alpha()
                    break
            
            if img:
                # Ajuste de tamanho
                if nome in ["bulbasaur", "charmander", "squirtle"]:
                    tam = (150, 150)
                elif nome in ["ivysaur", "charmeleon", "wartortle"]:
                    tam = (200, 200)
                else:
                    tam = (280, 280)
                self.sprites[nome.capitalize()] = pygame.transform.scale(img, tam)
            else:
                # Placeholder
                surf = pygame.Surface((100, 100))
                surf.fill((255, 0, 255))
                self.sprites[nome.capitalize()] = surf

    def desenhar_hud(self, pkmn, x, y, is_player):
        # Caixa de HP
        pygame.draw.rect(self.screen, BEGE_HUD, (x, y, 260, 70), border_radius=5)
        pygame.draw.rect(self.screen, PRETO, (x, y, 260, 70), 3, border_radius=5)
        
        txt = self.fonte_nome.render(f"{pkmn.nome.upper()}  Lv{pkmn.level}", True, PRETO)
        self.screen.blit(txt, (x + 10, y + 5))
        
        # Barra de vida
        pygame.draw.rect(self.screen, (100, 100, 100), (x + 10, y + 35, 230, 12))
        pct = pkmn.hp / pkmn.max_hp
        cor = VERDE_HP if pct > 0.5 else AMARELO_HP if pct > 0.2 else VERMELHO_HP
        pygame.draw.rect(self.screen, cor, (x + 10, y + 35, int(230 * pct), 12))
        
        if is_player:
            txt_hp = self.fonte_nome.render(f"{pkmn.hp}/{pkmn.max_hp}", True, PRETO)
            self.screen.blit(txt_hp, (x + 160, y + 48))

    def desenhar_sprites(self):
        # Sombras
        sombra = pygame.Surface((200, 50), pygame.SRCALPHA)
        pygame.draw.ellipse(sombra, (0, 0, 0, 70), (0, 0, 200, 50))
        self.screen.blit(sombra, (580, 250))  # inimigo
        self.screen.blit(sombra, (160, 410))  # player

        # ========== AJUSTE DE ORIENTAÇÃO ==========
        # Se os sprites originais já estiverem virados para a direita (como na maioria das sprites):
        # - Para que o inimigo (Bulbasaur) olhe para o jogador, espelhamos ele horizontalmente.
        # - O jogador mantém a orientação original (direita).
        inimigo_sprite = pygame.transform.flip(self.sprites[self.inimigo.nome], True, False)
        player_sprite = self.sprites[self.player.nome]

        # Caso os sprites originais estejam virados para a esquerda, descomente as linhas abaixo
        # e comente as duas acima:
        # inimigo_sprite = self.sprites[self.inimigo.nome]  # sem flip
        # player_sprite = pygame.transform.flip(self.sprites[self.player.nome], True, False)

        # Se ambos já estiverem na orientação correta (inimigo para esquerda, jogador para direita),
        # basta usar os sprites sem flip:
        # inimigo_sprite = self.sprites[self.inimigo.nome]
        # player_sprite = self.sprites[self.player.nome]
        # =========================================

        self.screen.blit(inimigo_sprite, (600, 120))
        self.screen.blit(player_sprite, (180, 290))

    def loop(self):
        while True:
            self.screen.blit(self.fundo, (0, 0))
            self.desenhar_sprites()
            self.desenhar_hud(self.inimigo, 40, 40, False)
            self.desenhar_hud(self.player, 650, 330, True)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if self.estado == "ESCOLHA" and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_1 and len(self.player.moves) > 0:
                        self.processar_turno(0)
                    elif event.key == pygame.K_2 and len(self.player.moves) > 1:
                        self.processar_turno(1)
                    elif event.key == pygame.K_3 and len(self.player.moves) > 2:
                        self.processar_turno(2)
                    elif event.key == pygame.K_4 and len(self.player.moves) > 3:
                        self.processar_turno(3)

            # Caixa de Mensagem
            pygame.draw.rect(self.screen, AZUL_BARRA, (0, 430, LARGURA, 110))
            pygame.draw.rect(self.screen, BRANCO, (10, 440, LARGURA-20, 90), 4)
            msg_surf = self.fonte_msg.render(self.log, True, BRANCO)
            self.screen.blit(msg_surf, (40, 470))

            # Menu de movimentos
            if self.estado == "ESCOLHA":
                for i, m in enumerate(self.player.moves):
                    cor_golpe = (255, 255, 0)
                    txt = self.fonte_nome.render(f"[{i+1}] {m.nome}", True, cor_golpe)
                    self.screen.blit(txt, (680, 455 + (i * 35)))

            pygame.display.flip()
            self.clock.tick(FPS)

    def processar_turno(self, move_idx):
        self.batalha.executar_turno_player(move_idx)
        self.log = self.batalha.log
        self.estado = self.batalha.fase
        self.player = self.batalha.meu_pkmn
        self.inimigo = self.batalha.inimigo

if __name__ == "__main__":
    Jogo().loop()