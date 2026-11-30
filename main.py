
import pygame
import sys

from game.settings import WIDTH, HEIGHT, FPS, GAME_TITLE
from screens.gameplay import Gameplay


def main():

    pygame.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))

    pygame.display.set_caption(GAME_TITLE)

    clock = pygame.time.Clock()

    game = Gameplay()

    running = True

    while running:

        # Process events
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:
                    game.player.jump()

                if event.key == pygame.K_ESCAPE:
                    running = False
        # Update game logic
        game.update()

        # Render frame
        game.draw(screen)

        pygame.display.flip()

        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
