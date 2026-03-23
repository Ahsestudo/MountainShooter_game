import pygame
from .Const import *
from .PlayerShot import PlayerShot


class Player:
    """Classe responsável pelo comportamento do jogador."""

    def __init__(self, frames, assets, controls, start_pos):
        """
        Inicializa o jogador com animação, controles e atributos.

        :param frames: Lista de imagens (animação do jogador).
        :param assets: Recursos do jogo (sons, etc.).
        :param controls: Dicionário com as teclas de controle.
        :param start_pos: Posição inicial do jogador.
        """
        self.frames = frames
        self.assets = assets
        self.controls = controls

        # Controle de animação.
        self.index = 0
        self.image = self.frames[0]

        # Posição e colisão.
        self.rect = self.image.get_rect()
        self.rect.center = start_pos

        # Atributos principais.
        self.speed = PLAYER_SPEED
        self.health = PLAYER_MAX_HEALTH

        # Lista de tiros.
        self.shots = []

        # Controle de tempo entre tiros.
        self.shot_delay = 0

        # Power-ups.
        self.double_shot = False
        self.rapid_fire = False

        # Estado de invencibilidade temporária.
        self.invincible = False
        self.inv_timer = 0

    def animate(self):
        """
        Atualiza a animação do jogador.

        Alterna os frames criando efeito de movimento.
        """
        self.index += 0.2

        if self.index >= len(self.frames):
            self.index = 0

        self.image = self.frames[int(self.index)]

    def shoot(self):
        """
        Dispara tiros do jogador.

        Pode disparar:
        - um tiro normal;
        - dois tiros (double shot).
        """
        # Reproduz som do disparo.
        self.assets.shoot_sound.play()

        if self.double_shot:
            self.shots.append(
                PlayerShot(self.rect.right, self.rect.centery - 10)
            )
            self.shots.append(
                PlayerShot(self.rect.right, self.rect.centery + 10)
            )
        else:
            self.shots.append(
                PlayerShot(self.rect.right, self.rect.centery)
            )

    def update(self):
        """
        Atualiza o estado do jogador a cada frame.

        Controla:
        - movimentação;
        - disparos;
        - animação;
        - invencibilidade;
        - tiros ativos.
        """
        keys = pygame.key.get_pressed()

        # Movimentação baseada nos controles definidos.
        if keys[self.controls["up"]]:
            self.rect.y -= self.speed
        if keys[self.controls["down"]]:
            self.rect.y += self.speed
        if keys[self.controls["left"]]:
            self.rect.x -= self.speed
        if keys[self.controls["right"]]:
            self.rect.x += self.speed

        # Mantém o jogador dentro da tela.
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

        # Atualiza animação.
        self.animate()

        # Controle de disparo.
        self.shot_delay += 1
        delay = 5 if self.rapid_fire else 10

        if keys[self.controls["shoot"]] and self.shot_delay > delay:
            self.shoot()
            self.shot_delay = 0

        # Controle de invencibilidade temporária.
        if self.invincible:
            self.inv_timer += 1

            if self.inv_timer > PLAYER_INV_TIME:
                self.invincible = False
                self.inv_timer = 0

        # Atualiza os tiros ativos.
        for shot in self.shots:
            shot.update()

        # Remove tiros fora da tela.
        self.shots = [s for s in self.shots if not s.offscreen()]

    def damage(self, value):
        """
        Aplica dano ao jogador.

        Ativa invencibilidade temporária após receber dano.

        :param value: Quantidade de dano recebido.
        """
        if self.invincible:
            return

        self.health -= value
        self.invincible = True
        self.inv_timer = 0

        # Reproduz som de dano.
        self.assets.hit_sound.play()

    def draw(self, screen):
        """
        Desenha o jogador e seus tiros na tela.

        O jogador pisca quando está invencível.
        """
        # Efeito visual de invencibilidade (piscar).
        if self.invincible:
            if self.inv_timer % 6 < 3:
                screen.blit(self.image, self.rect)
        else:
            screen.blit(self.image, self.rect)

        # Desenha os tiros.
        for shot in self.shots:
            shot.draw(screen)