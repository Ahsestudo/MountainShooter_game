import pygame
from .Const import *


class Level:
    """Classe responsável pelo controle das fases do jogo."""

    def __init__(self):
        """Inicializa o sistema de níveis."""
        self.reset()

    def update(self):
        """
        Atualiza o estado da fase.

        Controla:
        - tempo restante da fase normal;
        - tempo do boss.
        """
        if not self.boss_mode:
            # Diminui o tempo da fase.
            self.timer -= 1

            # Quando o tempo acaba, avança para a próxima fase.
            if self.timer <= 0:
                self.next_level()
        else:
            # Diminui o tempo do boss.
            self.boss_timer -= 1

    def next_level(self):
        """
        Avança para a próxima fase.

        Ativa o modo boss quando atinge o nível final.
        """
        self.level += 1

        # Se for a última fase, ativa o modo boss.
        if self.level == LEVEL_TOTAL:
            self.boss_mode = True
        else:
            # Reinicia o tempo da próxima fase.
            self.timer = LEVEL_TIME * FPS

    def boss_time_over(self):
        """
        Verifica se o tempo do boss acabou.

        :return: True se o tempo for menor ou igual a zero.
        """
        return self.boss_timer <= 0

    def is_boss(self):
        """
        Verifica se está no modo boss.

        :return: True se estiver na fase do boss.
        """
        return self.boss_mode

    def reset(self):
        """
        Reinicia o sistema de fases.

        Define:
        - nível inicial;
        - tempo padrão das fases;
        - tempo do boss;
        - desativa modo boss.
        """
        self.level = 1
        self.timer = LEVEL_TIME * FPS
        self.boss_timer = BOSS_TIME * FPS
        self.boss_mode = False

    def draw(self, screen):
        """
        Desenha as informações da fase na tela.

        Mostra:
        - número da fase ou boss;
        - tempo restante.
        """
        font = pygame.font.SysFont(None, 30)

        # Define o texto dependendo do modo atual.
        if not self.boss_mode:
            time_left = int(self.timer / FPS)
            text = f"FASE {self.level} - {time_left}s"
        else:
            time_left = int(self.boss_timer / FPS)
            text = f"BOSS - {time_left}s"

        # Renderiza e desenha o texto na tela.
        img = font.render(text, True, WHITE)
        screen.blit(img, (300, 10))