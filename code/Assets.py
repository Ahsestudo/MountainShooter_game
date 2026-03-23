import os
import pygame


class SilentSound:
    """Classe de fallback para sons quando o áudio não puder ser carregado."""

    def play(self):
        """Método vazio para manter compatibilidade com pygame.mixer.Sound."""
        pass


class Assets:
    """Responsável por carregar e armazenar os recursos do jogo."""

    def __init__(self):
        """Inicializa áudio, imagens, sons e animações do jogo."""
        self.audio_ok = False

        # Tenta inicializar o sistema de áudio do pygame.
        # Caso falhe, o jogo continuará funcionando sem som.
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            self.audio_ok = True
        except pygame.error:
            self.audio_ok = False

        # Carrega os frames dos jogadores.
        self.player1_frames = self.load_single_ship_frames(
            "assets/ships/player1.png", (80, 60)
        )
        self.player2_frames = self.load_single_ship_frames(
            "assets/ships/player2.png", (80, 60)
        )

        # Carrega as naves inimigas e o chefe.
        self.enemy1 = self.load_ship(
            "assets/ships/enemy1.png", (72, 52), (200, 80, 80)
        )
        self.enemy2 = self.load_ship(
            "assets/ships/enemy2.png", (72, 52), (180, 140, 80)
        )
        self.enemy3 = self.load_ship(
            "assets/ships/enemy3.png", (72, 52), (120, 180, 255)
        )
        self.boss = self.load_ship(
            "assets/ships/boss.png", (180, 120), (255, 120, 0)
        )

        # Carrega o fundo do menu e os frames da explosão.
        self.menu_bg = self.load_menu_background()
        self.explosion = self.build_explosion_frames()

        # Carrega os efeitos sonoros do jogo.
        self.shoot_sound = self.load_sound("assets/sounds/shoot.wav")
        self.explosion_sound = self.load_sound("assets/sounds/explosion.wav")
        self.hit_sound = self.load_sound("assets/sounds/hit.wav")
        self.boss_sound = self.load_sound("assets/sounds/boss.wav")

    def load_sound(self, path):
        """
        Carrega um arquivo de som.

        Retorna um objeto de som real se o áudio estiver disponível e o arquivo
        existir. Caso contrário, retorna um objeto silencioso.
        """
        if self.audio_ok and os.path.exists(path):
            try:
                return pygame.mixer.Sound(path)
            except pygame.error:
                return SilentSound()
        return SilentSound()

    def load_menu_background(self):
        """
        Carrega a imagem de fundo do menu.

        Se 'menu_bg.png' não existir, tenta usar 'bg1.png' como alternativa.
        Se nenhuma imagem for encontrada, cria uma superfície simples.
        """
        path = os.path.join("assets", "menu", "menu_bg.png")

        # Se não existir menu_bg.png, usa bg1.png como fundo alternativo.
        if not os.path.exists(path):
            path = os.path.join("assets", "backgrounds", "bg1.png")

        # Caso a imagem exista, carrega e redimensiona para o tamanho da tela.
        if os.path.exists(path):
            img = pygame.image.load(path).convert()
            return pygame.transform.scale(img, (800, 480))

        # Caso nenhuma imagem seja encontrada, cria um fundo sólido.
        surf = pygame.Surface((800, 480))
        surf.fill((10, 10, 30))
        return surf

    def load_single_ship_frames(self, path, size):
        """
        Carrega uma nave com apenas um frame.

        Se a imagem existir, ela será carregada e redimensionada.
        Caso contrário, será criada uma nave simples desenhada com polígono.
        """
        if os.path.exists(path):
            img = pygame.image.load(path).convert_alpha()
            img = pygame.transform.scale(img, size)
            return [img]

        # Cria uma superfície transparente para desenhar uma nave substituta.
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.polygon(
            surf,
            (80, 220, 255),
            [
                (8, size[1] // 2),
                (size[0] - 22, 4),
                (size[0] - 4, size[1] // 2),
                (size[0] - 22, size[1] - 4),
            ]
        )
        return [surf]

    def load_ship(self, path, size, fallback_color):
        """
        Carrega uma nave inimiga ou chefe.

        Se a imagem existir, ela será usada.
        Caso contrário, cria uma forma simples com a cor de fallback.
        """
        if os.path.exists(path):
            img = pygame.image.load(path).convert_alpha()
            return pygame.transform.scale(img, size)

        # Cria uma superfície transparente para desenhar uma nave substituta.
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.polygon(
            surf,
            fallback_color,
            [
                (size[0] - 4, size[1] // 2),
                (20, 4),
                (0, size[1] // 2),
                (20, size[1] - 4),
            ]
        )
        return surf

    def build_explosion_frames(self):
        """
        Cria uma sequência de frames para a animação de explosão.

        Cada frame é desenhado manualmente com círculos de tamanhos e cores
        diferentes para simular o efeito visual.
        """
        frames = []

        # Define os tamanhos progressivos da explosão.
        for size in [10, 16, 22, 28, 34, 40]:
            surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)

            # Camada externa da explosão.
            pygame.draw.circle(surf, (255, 230, 120), (size, size), size)

            # Camada intermediária da explosão.
            pygame.draw.circle(surf, (255, 150, 0), (size, size), int(size * 0.65))

            # Núcleo da explosão.
            pygame.draw.circle(surf, (255, 80, 0), (size, size), int(size * 0.35))

            frames.append(surf)

        return frames