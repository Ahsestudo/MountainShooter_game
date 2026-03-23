import pygame
from .Const import *


class EnemyShot:
    """Classe responsável pelos tiros disparados pelos inimigos."""

    def __init__(self, x, y):
        """
        Inicializa o tiro com posição, velocidade e dano.

        :param x: Posição horizontal inicial do tiro.
        :param y: Posição vertical inicial do tiro.
        """
        # Cria o retângulo do tiro com tamanho fixo.
        self.rect = pygame.Rect(x - 18, y - 2, 18, 4)

        # Define a velocidade e o dano do tiro.
        self.speed = ENEMY_SHOT_SPEED
        self.damage = ENEMY_DAMAGE

    def update(self):
        """
        Atualiza a posição do tiro a cada frame.

        Move o tiro para a esquerda.
        """
        self.rect.x -= self.speed

    def offscreen(self):
        """
        Verifica se o tiro saiu da tela.

        :return: True se o tiro estiver fora da tela.
        """
        return self.rect.right < 0

    def draw(self, screen):
        """
        Desenha o tiro na tela.

        :param screen: Superfície onde o jogo é renderizado.
        """
        pygame.draw.rect(screen, RED, self.rect, border_radius=2)