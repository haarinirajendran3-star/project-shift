
import pygame

from game.settings import (
    WIDTH,
    HEIGHT,
    PLATFORM_COLOR,
    CYAN,
    DARK_BLUE
)


class World:

    def __init__(self):

        self.platforms = [

            # Main ground
            pygame.Rect(0, 490, WIDTH, 50),

            # Floating platforms
            pygame.Rect(170, 400, 160, 18),
            pygame.Rect(400, 325, 150, 18),
            pygame.Rect(650, 245, 160, 18),

            # Small platform
            pygame.Rect(300, 170, 120, 18)

        ]

    def draw(self, screen):

        for platform in self.platforms:

            pygame.draw.rect(
                screen,
                PLATFORM_COLOR,
                platform
            )

            # Neon platform edge
            pygame.draw.rect(
                screen,
                CYAN,
                (platform.x, platform.y, platform.width, 3)
            )
