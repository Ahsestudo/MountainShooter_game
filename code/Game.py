import pygame
import random

from .Const import *
from .Player import Player
from .Enemy import Enemy
from .Boss import Boss
from .Background import Background
from .Level import Level
from .Menu import Menu
from .Explosion import Explosion
from .Assets import Assets
from .PowerUp import PowerUp

from database.score_repository import ScoreRepository


class Game:
    """Classe principal que controla todo o fluxo do jogo."""

    def __init__(self):
        """Inicializa todos os componentes do jogo."""
        self.screen = pygame.display.get_surface()
        self.clock = pygame.time.Clock()

        self.state = MENU
        self.game_mode = MODE_SOLO

        self.assets = Assets()
        self.background = Background()

        self.player1 = None
        self.player2 = None

        self.enemies = []
        self.explosions = []
        self.powerups = []
        self.boss = None

        self.level = Level()
        self.menu = Menu(self.assets)

        self.spawn_timer = 0
        self.score = 0

        self.repo = ScoreRepository()

        self.create_players()

    def create_players(self):
        """Cria os jogadores de acordo com o modo de jogo."""
        self.player1 = Player(
            self.assets.player1_frames,
            self.assets,
            {
                "up": pygame.K_w,
                "down": pygame.K_s,
                "left": pygame.K_a,
                "right": pygame.K_d,
                "shoot": pygame.K_SPACE
            },
            (100, HEIGHT // 2 - 60 if self.game_mode == MODE_COOP else HEIGHT // 2)
        )

        if self.game_mode == MODE_COOP:
            self.player2 = Player(
                self.assets.player2_frames,
                self.assets,
                {
                    "up": pygame.K_UP,
                    "down": pygame.K_DOWN,
                    "left": pygame.K_LEFT,
                    "right": pygame.K_RIGHT,
                    "shoot": pygame.K_RSHIFT
                },
                (100, HEIGHT // 2 + 60)
            )
        else:
            self.player2 = None

    def get_players(self):
        """Retorna uma lista com os jogadores ativos."""
        players = [self.player1]
        if self.player2 is not None:
            players.append(self.player2)
        return players

    def run(self):
        """Loop principal do jogo."""
        running = True

        while running:
            self.clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            if self.state == MENU:
                self.update_menu()
            elif self.state == PLAYING:
                self.update_game()
            elif self.state == SCORE:
                self.update_score()

            self.draw()

        pygame.quit()

    def update_menu(self):
        """Atualiza o menu principal."""
        state = self.menu.update()

        if state == PLAYING:
            self.game_mode = self.menu.start_mode
            self.reset()
            self.state = PLAYING

        if self.menu.state == SCORE:
            self.state = SCORE

    def update_score(self):
        """Atualiza a tela de pontuação."""
        self.menu.update_score()

        if self.menu.state == MENU:
            self.state = MENU

    def update_game(self):
        """Atualiza toda a lógica do jogo durante a partida."""
        self.background.update()

        self.player1.update()
        if self.player2 is not None:
            self.player2.update()

        self.level.update()

        if self.level.is_boss():
            self.background.set_theme("boss")
        else:
            lvl = min(self.level.level, 5)
            self.background.set_theme(lvl)

        if not self.level.is_boss():
            self.spawn_timer += 1

            if self.spawn_timer > 60:
                y = random.randint(50, HEIGHT - 90)
                self.enemies.append(
                    Enemy(WIDTH, y, self.level.level, self.assets)
                )
                self.spawn_timer = 0

        if self.level.is_boss() and self.boss is None:
            self.boss = Boss(self.assets)

        for enemy in self.enemies:
            enemy.update()

        if self.boss:
            self.boss.update()

        for exp in self.explosions:
            exp.update()
        self.explosions = [e for e in self.explosions if not e.finished]

        for p in self.powerups:
            p.update()
        self.powerups = [p for p in self.powerups if p.rect.right > 0]

        self.check_collisions()
        self.enemies = [e for e in self.enemies if not e.dead()]

        if self.level.is_boss() and self.level.boss_time_over():
            self.game_over()

        if all(player.health <= 0 for player in self.get_players()):
            self.game_over()

    def check_player_shots_against_enemies(self, player):
        """Verifica colisão entre tiros do jogador e inimigos."""
        for shot in player.shots[:]:
            for enemy in self.enemies:
                if shot.rect.colliderect(enemy.rect):
                    enemy.take_damage(shot.damage)

                    if shot in player.shots:
                        player.shots.remove(shot)

                    if enemy.dead():
                        self.explosions.append(
                            Explosion(
                                enemy.rect.centerx,
                                enemy.rect.centery,
                                self.assets.explosion,
                                self.assets.explosion_sound
                            )
                        )
                        self.score += 10

                        if random.random() < POWERUP_DROP_CHANCE:
                            self.powerups.append(
                                PowerUp(enemy.rect.centerx, enemy.rect.centery)
                            )
                    break

    def check_player_shots_against_boss(self, player):
        """Verifica colisão entre tiros do jogador e boss."""
        if not self.boss:
            return

        for shot in player.shots[:]:
            if shot.rect.colliderect(self.boss.rect):
                self.boss.take_damage(shot.damage)

                if shot in player.shots:
                    player.shots.remove(shot)

                if self.boss.dead():
                    self.explosions.append(
                        Explosion(
                            self.boss.rect.centerx,
                            self.boss.rect.centery,
                            self.assets.explosion,
                            self.assets.explosion_sound
                        )
                    )
                    self.score += 500
                    self.game_win()

    def check_collisions(self):
        """Verifica todas as colisões do jogo."""
        players = self.get_players()

        for player in players:
            self.check_player_shots_against_enemies(player)
            self.check_player_shots_against_boss(player)

        for player in players:
            for enemy in self.enemies:
                if enemy.rect.colliderect(player.rect):
                    player.damage(ENEMY_COLLISION_DAMAGE)

                for shot in enemy.shots[:]:
                    if shot.rect.colliderect(player.rect):
                        player.damage(shot.damage)
                        if shot in enemy.shots:
                            enemy.shots.remove(shot)

            if self.boss:
                if self.boss.rect.colliderect(player.rect):
                    player.damage(BOSS_DAMAGE)

                for shot in self.boss.shots[:]:
                    if shot.rect.colliderect(player.rect):
                        player.damage(shot.damage)
                        if shot in self.boss.shots:
                            self.boss.shots.remove(shot)

            for p in self.powerups[:]:
                if p.rect.colliderect(player.rect):
                    p.apply(player)
                    if p in self.powerups:
                        self.powerups.remove(p)

    def game_over(self):
        """Finaliza o jogo em derrota."""
        self.repo.save("PLAYER", self.score)
        self.state = MENU

    def game_win(self):
        """Finaliza o jogo em vitória."""
        self.repo.save("PLAYER", self.score)
        self.state = MENU

    def reset(self):
        """Reinicia o estado do jogo."""
        self.create_players()
        self.enemies = []
        self.explosions = []
        self.powerups = []
        self.boss = None
        self.level.reset()
        self.score = 0
        self.spawn_timer = 0
        self.background.set_theme(1)

    def draw(self):
        """Desenha todos os elementos na tela."""
        if self.state == MENU:
            self.menu.draw(self.screen)

        elif self.state == SCORE:
            self.menu.draw_score(self.screen)

        elif self.state == PLAYING:
            self.background.draw(self.screen)

            self.player1.draw(self.screen)
            if self.player2 is not None:
                self.player2.draw(self.screen)

            for enemy in self.enemies:
                enemy.draw(self.screen)

            if self.boss:
                self.boss.draw(self.screen)

            for exp in self.explosions:
                exp.draw(self.screen)

            for p in self.powerups:
                p.draw(self.screen)

            self.level.draw(self.screen)
            self.draw_ui()

        pygame.display.flip()

    def draw_ui(self):
        """Desenha interface de vida, score e modo."""
        font = pygame.font.SysFont(None, 28)

        pygame.draw.rect(self.screen, RED, (10, 40, 100, 10))
        pygame.draw.rect(
            self.screen, GREEN, (10, 40, max(0, self.player1.health), 10)
        )
        self.screen.blit(font.render("P1", True, WHITE), (115, 32))

        if self.player2 is not None:
            pygame.draw.rect(self.screen, RED, (10, 60, 100, 10))
            pygame.draw.rect(
                self.screen, GREEN, (10, 60, max(0, self.player2.health), 10)
            )
            self.screen.blit(font.render("P2", True, WHITE), (115, 52))

        mode_text = "SOLO" if self.game_mode == MODE_SOLO else "COOP"
        self.screen.blit(
            font.render(f"MODE: {mode_text}", True, WHITE), (10, 10)
        )
        self.screen.blit(
            font.render(f"SCORE: {self.score}", True, WHITE), (620, 10)
        )