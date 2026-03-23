import os
import pygame
from .Const import *


class Background:
    """Gerencia o fundo do jogo, estrelas e transições entre fases."""

    def __init__(self):
        """Inicializa os estados do fundo, transição e efeito de parallax."""
        self.current_level = 1
        self.next_level = 1

        # Carrega todas as imagens de fundo disponíveis.
        self.images = self.load_backgrounds()

        # Define o fundo atual e o próximo fundo inicialmente como o da fase 1.
        self.current_surface = self.images[1]
        self.next_surface = self.images[1]

        # Controla o efeito de transição entre fundos.
        self.fade_alpha = 0
        self.is_transitioning = False

        # Controla a animação das estrelas.
        self.star_timer = 0
        self.stars = self.create_stars()

        # Controla o deslocamento horizontal do fundo para efeito de scroll.
        self.scroll_x = 0

    def create_stars(self):
        """
        Cria uma lista de estrelas com posição e tamanho.

        Cada estrela é armazenada como uma lista contendo:
        [posição_x, posição_y, raio]
        """
        stars = []

        for i in range(35):
            x = (i * 23) % WIDTH
            y = (i * 17) % HEIGHT
            radius = 1 + (i % 2)
            stars.append([x, y, radius])

        return stars

    def load_img(self, path, fallback_color):
        """
        Carrega uma imagem de fundo.

        Se o arquivo existir, a imagem é carregada e redimensionada.
        Caso contrário, cria uma superfície preenchida com uma cor padrão.
        """
        if os.path.exists(path):
            img = pygame.image.load(path).convert()
            return pygame.transform.scale(img, (WIDTH, HEIGHT))

        surf = pygame.Surface((WIDTH, HEIGHT))
        surf.fill(fallback_color)
        return surf

    def load_backgrounds(self):
        """
        Carrega todos os fundos do jogo.

        Retorna um dicionário em que a chave representa a fase e o valor
        é a superfície correspondente ao fundo.
        """
        return {
            1: self.load_img("assets/backgrounds/bg1.png", (20, 20, 40)),
            2: self.load_img("assets/backgrounds/bg2.png", (30, 30, 80)),
            3: self.load_img("assets/backgrounds/bg3.png", (80, 120, 160)),
            4: self.load_img("assets/backgrounds/bg4.png", (40, 80, 120)),
            5: self.load_img("assets/backgrounds/bg5.png", (120, 80, 80)),
            "boss": self.load_img("assets/backgrounds/bg5.png", (10, 10, 10)),
        }

    def set_theme(self, level):
        """
        Define uma nova temática de fundo para a fase.

        Só inicia a transição se o nível for diferente do atual e não houver
        outra transição em andamento.
        """
        if level != self.current_level and not self.is_transitioning:
            self.next_level = level
            self.next_surface = self.images[level]
            self.fade_alpha = 0
            self.is_transitioning = True

    def update(self):
        """
        Atualiza o estado do fundo.

        Controla:
        - animação das estrelas;
        - deslocamento do scroll horizontal;
        - transição entre fundos.
        """
        self.star_timer += 1

        # Define a velocidade do parallax no eixo horizontal.
        self.scroll_x -= 1
        if self.scroll_x <= -WIDTH:
            self.scroll_x = 0

        # Atualiza a transição suave entre o fundo atual e o próximo.
        if self.is_transitioning:
            self.fade_alpha += 8

            if self.fade_alpha >= 255:
                self.fade_alpha = 255
                self.current_level = self.next_level
                self.current_surface = self.next_surface
                self.is_transitioning = False

    def draw_stars(self, screen):
        """
        Desenha as estrelas na tela.

        As estrelas piscam com o tempo e também se movem lentamente para criar
        sensação de profundidade junto com o scroll do fundo.
        """
        for i, (x, y, radius) in enumerate(self.stars):
            blink = (self.star_timer + i * 7) % 60
            color = (255, 255, 255) if blink < 30 else (180, 180, 220)

            # As estrelas acompanham o movimento do fundo de forma mais lenta.
            sx = (x + self.scroll_x * 0.2) % WIDTH
            pygame.draw.circle(screen, color, (int(sx), y), radius)

    def draw_scrolling_bg(self, screen, surface, offset):
        """
        Desenha o fundo com repetição lateral para criar scroll contínuo.

        Uma imagem é desenhada na posição atual e outra logo ao lado,
        permitindo o efeito de deslocamento infinito.
        """
        screen.blit(surface, (offset, 0))
        screen.blit(surface, (offset + WIDTH, 0))

    def draw(self, screen):
        """
        Desenha o fundo completo na tela.

        Mostra:
        - fundo principal com scroll;
        - estrelas animadas;
        - camada de transição, se houver troca de fase.
        """
        # Desenha o fundo principal com deslocamento horizontal.
        self.draw_scrolling_bg(screen, self.current_surface, self.scroll_x)

        # Desenha as estrelas sobre o fundo.
        self.draw_stars(screen)

        # Se houver transição, desenha o próximo fundo com transparência.
        if self.is_transitioning:
            overlay = self.next_surface.copy()
            overlay.set_alpha(self.fade_alpha)

            screen.blit(overlay, (self.scroll_x, 0))
            screen.blit(overlay, (self.scroll_x + WIDTH, 0))