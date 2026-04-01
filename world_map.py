# world_map.py
import pygame

class MapaMundi:
    def __init__(self, screen, locais):
        self.screen = screen
        self.locais = locais
        self.font = pygame.font.SysFont("Arial", 16, bold=True)
        try:
            img = pygame.image.load("mapa.jpg").convert()
            largura = int(screen.get_width() * 0.9)
            altura = int(screen.get_height() * 0.85)
            self.bg = pygame.transform.scale(img, (largura, altura))
            self.offset_x = (screen.get_width() - largura) // 2
            self.offset_y = (screen.get_height() - altura) // 2
        except:
            self.bg = None

    def desenhar(self):
        self.screen.fill((10, 20, 30))
        if self.bg:
            self.screen.blit(self.bg, (self.offset_x, self.offset_y))
        for nome, info in self.locais.items():
            px = info["pos"][0] + self.offset_x
            py = info["pos"][1] + self.offset_y
            cor = (255, 215, 0) if info["tipo"] == "Escola" else (0, 255, 100)
            pygame.draw.circle(self.screen, (255, 255, 255), (px, py), 5)
            pygame.draw.circle(self.screen, cor, (px, py), 3)
            txt = self.font.render(nome, True, (255, 255, 255))
            self.screen.blit(txt, (px + 8, py - 10))

    def detectar_clique(self, m_pos):
        for nome, info in self.locais.items():
            px = info["pos"][0] + self.offset_x
            py = info["pos"][1] + self.offset_y
            if ((m_pos[0]-px)**2 + (m_pos[1]-py)**2)**0.5 < 15:
                return nome
        return None