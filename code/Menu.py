import pygame
from .Const import *
from database.score_repository import ScoreRepository


class Menu:
    """Classe responsável pelo menu principal e tela de pontuação."""

    def __init__(self, assets):
        """
        Inicializa o menu com recursos visuais e opções.

        :param assets: Recursos gráficos carregados do jogo.
        """
        self.assets = assets

        # Estado atual do menu.
        self.state = MENU

        # Índice da opção selecionada.
        self.selected = 0

        # Modo de jogo selecionado ao iniciar.
        self.start_mode = MODE_SOLO

        # Lista de opções exibidas no menu.
        self.options = [
            "START SOLO",
            "START COOP",
            "TOP SCORE",
            "EXIT"
        ]

        # Repositório de pontuação.
        self.repo = ScoreRepository()

    def update(self):
        """
        Atualiza a navegação do menu.

        Controla:
        - movimentação entre opções;
        - seleção de opções.
        """
        keys = pygame.key.get_pressed()

        # Move seleção para baixo.
        if keys[pygame.K_DOWN]:
            self.selected += 1
            pygame.time.delay(150)

        # Move seleção para cima.
        if keys[pygame.K_UP]:
            self.selected -= 1
            pygame.time.delay(150)

        # Mantém o índice dentro do limite da lista.
        self.selected %= len(self.options)

        # Seleção com tecla ENTER.
        if keys[pygame.K_RETURN]:
            if self.selected == 0:
                self.start_mode = MODE_SOLO
                return PLAYING

            if self.selected == 1:
                self.start_mode = MODE_COOP
                return PLAYING

            if self.selected == 2:
                self.state = SCORE

            if self.selected == 3:
                pygame.quit()
                exit()

        return MENU

    def update_score(self):
        """
        Atualiza a tela de pontuação.

        Permite retornar ao menu pressionando ESC.
        """
        keys = pygame.key.get_pressed()

        if keys[pygame.K_ESCAPE]:
            self.state = MENU

    def draw(self, screen):
        """
        Desenha o menu principal na tela.

        Mostra:
        - fundo;
        - título;
        - opções;
        - dica de controle.
        """
        # Fundo do menu.
        screen.blit(self.assets.menu_bg, (0, 0))

        # Overlay escuro semi-transparente.
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        screen.blit(overlay, (0, 0))

        # Fontes utilizadas.
        title_font = pygame.font.SysFont(None, 62)
        option_font = pygame.font.SysFont(None, 40)
        info_font = pygame.font.SysFont(None, 24)

        # Título do jogo.
        title = title_font.render("MOUNTAIN SHOOTER", True, WHITE)
        screen.blit(title, (155, 60))

        # Desenha as opções do menu.
        for i, option in enumerate(self.options):
            color = YELLOW if i == self.selected else WHITE
            text = option_font.render(option, True, color)
            screen.blit(text, (285, 180 + i * 50))

        # Dica de controle.
        hint = info_font.render("ENTER = selecionar", True, WHITE)
        screen.blit(hint, (320, 420))

    def draw_score(self, screen):
        """
        Desenha a tela de ranking (Top 10).

        Mostra:
        - fundo;
        - lista de pontuações;
        - instrução para voltar.
        """
        # Fundo do menu.
        screen.blit(self.assets.menu_bg, (0, 0))

        # Overlay escuro mais forte.
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 160))
        screen.blit(overlay, (0, 0))

        # Fontes utilizadas.
        title_font = pygame.font.SysFont(None, 50)
        font = pygame.font.SysFont(None, 30)

        # Título da tela de ranking.
        title = title_font.render("TOP 10 SCORE", True, WHITE)
        screen.blit(title, (250, 50))

        # Obtém os scores do banco de dados.
        scores = self.repo.top10()

        # Exibe a lista de pontuações.
        y = 140
        for i, score in enumerate(scores, start=1):
            text = f"{i:02d}. {score[0]}  -  {score[1]}"
            img = font.render(text, True, WHITE)
            screen.blit(img, (220, y))
            y += 30

        # Texto para voltar ao menu.
        back = font.render("ESC - BACK", True, YELLOW)
        screen.blit(back, (250, 420))