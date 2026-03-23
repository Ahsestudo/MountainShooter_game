# Dimensões da janela do jogo.
WIDTH = 800
HEIGHT = 480

# Taxa de quadros por segundo.
FPS = 60

# Configurações do jogador.
PLAYER_SPEED = 5
PLAYER_MAX_HEALTH = 100
PLAYER_SHOT_SPEED = 10
PLAYER_SHOT_DAMAGE = 3
PLAYER_INV_TIME = 60

# Configurações dos inimigos.
ENEMY_SPEED = 2
ENEMY_SHOT_SPEED = 6
ENEMY_DAMAGE = 3
ENEMY_COLLISION_DAMAGE = 2

# Configurações do chefe (boss).
BOSS_HEALTH = 100
BOSS_DAMAGE = 10
BOSS_SPEED = 2
BOSS_FORWARD_SPEED = 40
BOSS_TIME = 30

# Configurações dos power-ups.
POWERUP_DROP_CHANCE = 0.10
POWERUP_SPEED = 2
POWERUP_HEAL = 20

# Configurações das fases.
LEVEL_TIME = 30
LEVEL_TOTAL = 5

# Vida dos inimigos por tipo ou fase.
ENEMY_HEALTH = {
    1: 3,
    2: 6,
    3: 9,
    4: 12,
}

# Velocidade relativa das camadas do efeito parallax.
PARALLAX_LAYER_1 = 0.15
PARALLAX_LAYER_2 = 0.35
PARALLAX_LAYER_3 = 0.65
PARALLAX_LAYER_4 = 1.10

# Cores utilizadas na interface e nos elementos visuais do jogo.
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
ORANGE = (255, 120, 0)
CYAN = (0, 220, 255)

# Estados possíveis do jogo.
MENU = 0
PLAYING = 1
SCORE = 2

# Modos de jogo disponíveis.
MODE_SOLO = 1
MODE_COOP = 2