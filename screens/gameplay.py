
import pygame

from game.settings import *
from game.player import Player
from game.world import World


class Gameplay:

    def __init__(self):

        self.player = Player(60, 430)
        self.world = World()

        # Decorative stars
        self.stars = [
            (x * 73 % WIDTH, x * 37 % 400)
            for x in range(50)
        ]

    def draw_background(self, screen):

        screen.fill(BACKGROUND)

        for x, y in self.stars:

            pygame.draw.rect(
                screen,
                (100, 120, 180),
                (x, y, 2, 2)
            )

        # Futuristic horizon
        pygame.draw.line(
            screen,
            DARK_BLUE,
            (0, 455),
            (WIDTH, 455),
            2
        )

    def update(self):

        self.player.update(self.world.platforms)

    def draw(self, screen):

        self.draw_background(screen)

        self.world.draw(screen)

        self.player.draw(screen)

        # Game title
        font = pygame.font.Font(None, 34)

        title = font.render(
            "PROJECT SHIFT",
            True,
            CYAN
        )

        screen.blit(title, (25, 20))

        # Instructions
        small_font = pygame.font.Font(None, 24)

        instructions = small_font.render(
            "MOVE: A/D or ARROWS   JUMP: SPACE",
            True,
            WHITE
        )

        screen.blit(instructions, (25, 55))
