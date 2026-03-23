import random
import pygame

from .Const import *
from .EnemyShot import EnemyShot


class Boss:
    """Classe responsável pelo comportamento do chefe (boss) no jogo."""

    def __init__(self, assets):
        """
        Inicializa o boss com imagem, posição, vida e comportamento.

        :param assets: Objeto contendo os recursos carregados do jogo.
        """
        self.image = assets.boss
        self.rect = self.image.get_rect()

        # Define a posição inicial do boss na tela.
        self.rect.center = (650, HEIGHT // 2)

        # Define a vida máxima e atual do boss.
        self.max_health = BOSS_HEALTH
        self.health = BOSS_HEALTH

        # Controle de movimento vertical.
        self.direction = 1
        self.speed = BOSS_SPEED

        # Lista de tiros disparados pelo boss.
        self.shots = []

        # Temporizador para controle de disparos.
        self.shot_timer = 60

        # Estado de "raiva" (rage), ativado quando a vida cai pela metade.
        self.rage = False

    def update(self):
        """
        Atualiza o estado do boss a cada frame.

        Controla:
        - modo rage;
        - movimentação vertical;
        - disparos;
        - atualização dos tiros.
        """
        # Ativa o modo rage quando a vida estiver abaixo da metade.
        if self.health < self.max_health // 2:
            self.rage = True

        # Aumenta a velocidade no modo rage.
        speed = self.speed * (2 if self.rage else 1)

        # Move o boss verticalmente.
        self.rect.y += speed * self.direction

        # Inverte a direção ao atingir o topo da tela.
        if self.rect.top <= 0:
            self.direction = 1
            self.forward()

        # Inverte a direção ao atingir a parte inferior da tela.
        if self.rect.bottom >= HEIGHT:
            self.direction = -1
            self.forward()

        # Atualiza o temporizador de disparo.
        self.shot_timer -= 1

        # Define o intervalo de tiros baseado no modo rage.
        limit = 25 if self.rage else 60

        # Dispara tiros quando o tempo chega a zero.
        if self.shot_timer <= 0:
            self.shoot()
            self.shot_timer = random.randint(limit, limit + 20)

        # Atualiza todos os tiros ativos.
        for shot in self.shots:
            shot.update()

        # Remove tiros que saíram da tela.
        self.shots = [s for s in self.shots if not s.offscreen()]

    def forward(self):
        """
        Move o boss levemente para frente (à esquerda na tela).

        Limita o avanço para não ultrapassar uma posição mínima.
        """
        self.rect.x -= BOSS_FORWARD_SPEED

        if self.rect.x < 350:
            self.rect.x = 350

    def shoot(self):
        """
        Cria três tiros simultâneos em diferentes posições verticais.

        Todos os tiros recebem o mesmo dano definido para o boss.
        """
        # Cria três tiros: centro, acima e abaixo.
        shot1 = EnemyShot(self.rect.left, self.rect.centery)
        shot2 = EnemyShot(self.rect.left, self.rect.centery - 25)
        shot3 = EnemyShot(self.rect.left, self.rect.centery + 25)

        # Define o dano dos tiros.
        shot1.damage = BOSS_DAMAGE
        shot2.damage = BOSS_DAMAGE
        shot3.damage = BOSS_DAMAGE

        # Adiciona os tiros à lista.
        self.shots.extend([shot1, shot2, shot3])

    def take_damage(self, damage):
        """
        Aplica dano ao boss.

        :param damage: Quantidade de dano recebida.
        """
        self.health -= damage

    def dead(self):
        """
        Verifica se o boss foi derrotado.

        :return: True se a vida for menor ou igual a zero.
        """
        return self.health <= 0

    def draw(self, screen):
        """
        Desenha o boss, barra de vida e tiros na tela.

        :param screen: Superfície onde o jogo é renderizado.
        """
        # Desenha a imagem do boss.
        screen.blit(self.image, self.rect)

        # Desenha a barra de vida (fundo vermelho).
        pygame.draw.rect(
            screen, RED, (self.rect.x, self.rect.y - 12, 180, 8)
        )

        # Calcula a largura da barra de vida atual.
        current = max(0, (self.health / self.max_health) * 180)

        # Desenha a barra de vida atual (verde).
        pygame.draw.rect(
            screen, GREEN, (self.rect.x, self.rect.y - 12, current, 8)
        )

        # Desenha todos os tiros ativos.
        for shot in self.shots:
            shot.draw(screen)