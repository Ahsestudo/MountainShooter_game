import pygame
from .Const import *


class PlayerShot:
    """Classe responsável pelos tiros disparados pelo jogador."""

    def __init__(self, x, y):
        """
        Inicializa o tiro do jogador.

        :param x: Posição horizontal inicial.
        :param y: Posição vertical inicial.
        """
        # Cria o retângulo do tiro com tamanho fixo.
        self.rect = pygame.Rect(x, y - 2, 18, 4)

        # Define a velocidade e o dano do tiro.
        self.speed = PLAYER_SHOT_SPEED
        self.damage = PLAYER_SHOT_DAMAGE

    def update(self):
        """
        Atualiza a posição do tiro a cada frame.

        Move o tiro para a direita.
        """
        self.rect.x += self.speed

    def offscreen(self):
        """
        Verifica se o tiro saiu da tela.

        :return: True se o tiro ultrapassou o limite direito da tela.
        """
        return self.rect.left > WIDTH

    def draw(self, screen):
        """
        Desenha o tiro na tela.

        :param screen: Superfície onde o jogo é renderizado.
        """
        pygame.draw.rect(screen, YELLOW, self.rect, border_radius=2)