import random
import pygame
from .Const import *


class PowerUp:
    """Classe responsável pelos itens especiais coletáveis no jogo."""

    # Tipos possíveis de power-ups.
    TYPES = ["health", "double", "rapid"]

    def __init__(self, x, y):
        """
        Inicializa o power-up com tipo aleatório, aparência e posição.

        :param x: Posição horizontal inicial.
        :param y: Posição vertical inicial.
        """
        # Define o tipo do power-up aleatoriamente.
        self.type = random.choice(self.TYPES)

        # Cria a imagem base do power-up.
        self.image = pygame.Surface((20, 20))

        # Define a cor com base no tipo.
        if self.type == "health":
            self.image.fill((0, 255, 0))       # Verde (cura)
        elif self.type == "double":
            self.image.fill((0, 120, 255))     # Azul (tiro duplo)
        else:
            self.image.fill((255, 255, 0))     # Amarelo (tiro rápido)

        # Define posição e colisão.
        self.rect = self.image.get_rect(center=(x, y))

        # Velocidade de movimento.
        self.speed = POWERUP_SPEED

    def update(self):
        """
        Atualiza a posição do power-up.

        Move o item para a esquerda da tela.
        """
        self.rect.x -= self.speed

    def draw(self, screen):
        """
        Desenha o power-up na tela.

        :param screen: Superfície onde o jogo é renderizado.
        """
        screen.blit(self.image, self.rect)

    def apply(self, player):
        """
        Aplica o efeito do power-up ao jogador.

        :param player: Instância do jogador que coletou o item.
        """
        if self.type == "health":
            # Recupera vida sem ultrapassar o máximo.
            player.health = min(
                PLAYER_MAX_HEALTH,
                player.health + POWERUP_HEAL
            )

        elif self.type == "double":
            # Ativa tiro duplo.
            player.double_shot = True

        elif self.type == "rapid":
            # Ativa tiro rápido.
            player.rapid_fire = True