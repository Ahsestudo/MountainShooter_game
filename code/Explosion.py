class Explosion:
    """Classe responsável pela animação de explosões no jogo."""

    def __init__(self, x, y, frames, sound):
        """
        Inicializa a explosão com posição, frames e som.

        :param x: Posição horizontal da explosão.
        :param y: Posição vertical da explosão.
        :param frames: Lista de imagens que compõem a animação.
        :param sound: Som que será reproduzido ao iniciar a explosão.
        """
        # Lista de frames da animação.
        self.frames = frames

        # Índice atual da animação (float para controle suave).
        self.index = 0.0

        # Define o primeiro frame como imagem inicial.
        self.image = self.frames[0]

        # Define a posição central da explosão.
        self.rect = self.image.get_rect(center=(x, y))

        # Indica se a animação já terminou.
        self.finished = False

        # Reproduz o som da explosão.
        sound.play()

    def update(self):
        """
        Atualiza a animação da explosão.

        Avança os frames até o final da sequência.
        """
        # Avança o índice da animação.
        self.index += 0.28

        # Verifica se a animação terminou.
        if self.index >= len(self.frames):
            self.finished = True
            return

        # Atualiza o frame atual da explosão.
        self.image = self.frames[int(self.index)]

    def draw(self, screen):
        """
        Desenha a explosão na tela.

        :param screen: Superfície onde o jogo é renderizado.
        """
        screen.blit(self.image, self.rect)