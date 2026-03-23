import math
import random

from .Const import *
from .EnemyShot import EnemyShot


class Enemy:
    """Classe responsável pelo comportamento dos inimigos comuns."""

    def __init__(self, x, y, level, assets):
        """
        Inicializa o inimigo com posição, nível, atributos e comportamento.

        :param x: Posição horizontal inicial.
        :param y: Posição vertical inicial.
        :param level: Nível do inimigo (define dificuldade).
        :param assets: Recursos gráficos carregados.
        """
        # Garante que o nível máximo seja 4.
        self.level = min(level, 4)
        self.assets = assets

        # Seleciona a imagem de acordo com o nível do inimigo.
        if self.level == 1:
            self.image = self.assets.enemy1
        elif self.level == 2:
            self.image = self.assets.enemy2
        else:
            self.image = self.assets.enemy3

        # Define o retângulo de colisão e posição inicial.
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        # Define velocidade e vida baseadas no nível.
        self.speed = ENEMY_SPEED + (self.level - 1)
        self.health = ENEMY_HEALTH[self.level]

        # Lista de tiros disparados pelo inimigo.
        self.shots = []

        # Temporizador para disparo.
        self.shot_timer = random.randint(30, 120)

        # Parâmetros para movimento em onda (seno).
        self.base_y = y
        self.wave = 0.0
        self.wave_speed = random.uniform(0.05, 0.10)
        self.wave_height = random.randint(10, 28)

    def update(self):
        """
        Atualiza o comportamento do inimigo a cada frame.

        Controla:
        - movimento horizontal;
        - movimento em onda (seno);
        - disparos;
        - atualização dos tiros.
        """
        # Move o inimigo para a esquerda.
        self.rect.x -= self.speed

        # Atualiza a onda senoidal.
        self.wave += self.wave_speed
        self.rect.y = self.base_y + math.sin(self.wave) * self.wave_height

        # Atualiza o temporizador de disparo.
        self.shot_timer -= 1
        if self.shot_timer <= 0:
            self.shoot()
            self.shot_timer = random.randint(60, 140)

        # Atualiza todos os tiros ativos.
        for shot in self.shots:
            shot.update()

        # Remove tiros que saíram da tela.
        self.shots = [s for s in self.shots if not s.offscreen()]

    def shoot(self):
        """
        Cria um tiro partindo da posição atual do inimigo.
        """
        shot = EnemyShot(self.rect.left, self.rect.centery)
        self.shots.append(shot)

    def take_damage(self, damage):
        """
        Aplica dano ao inimigo.

        :param damage: Quantidade de dano recebido.
        """
        self.health -= damage

    def dead(self):
        """
        Verifica se o inimigo foi derrotado.

        :return: True se a vida for menor ou igual a zero.
        """
        return self.health <= 0

    def draw(self, screen):
        """
        Desenha o inimigo e seus tiros na tela.

        :param screen: Superfície onde o jogo é renderizado.
        """
        # Desenha o inimigo.
        screen.blit(self.image, self.rect)

        # Desenha os tiros ativos.
        for shot in self.shots:
            shot.draw(screen)