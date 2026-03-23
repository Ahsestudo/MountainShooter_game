import pygame
import sys

from code.Const import WIDTH, HEIGHT
from code.Game import Game


def main():
    """Função principal responsável por iniciar o jogo."""
    # Inicializa todos os módulos do pygame.
    pygame.init()

    try:
        # Define o título da janela do jogo.
        pygame.display.set_caption("Mountain Shooter")

        # Cria a janela com as dimensões definidas.
        pygame.display.set_mode((WIDTH, HEIGHT))

        # Instancia o jogo.
        game = Game()

        # Inicia o loop principal do jogo.
        game.run()

    except Exception as e:
        # Captura erros durante a execução do jogo.
        print("Erro ao iniciar o jogo:")
        print(e)

        # Encerra corretamente o pygame e o programa.
        pygame.quit()
        sys.exit(1)

    # Finaliza o pygame ao encerrar o jogo normalmente.
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    """Garante que o jogo só execute se este arquivo for o principal."""
    main()