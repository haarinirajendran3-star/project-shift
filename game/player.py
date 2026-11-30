
import pygame

from game.settings import (
    PLAYER_SPEED,
    PLAYER_JUMP,
    GRAVITY,
    MAX_FALL_SPEED,
    WIDTH
)


class Player:

    def __init__(self, x, y):

        self.rect = pygame.Rect(x, y, 30, 42)

        self.velocity_y = 0
        self.on_ground = False

    def handle_input(self):

        keys = pygame.key.get_pressed()

        dx = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= PLAYER_SPEED

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += PLAYER_SPEED

        if (keys[pygame.K_SPACE] or keys[pygame.K_UP]
                or keys[pygame.K_w]) and self.on_ground:

            self.velocity_y = PLAYER_JUMP
            self.on_ground = False

        return dx

    def update(self, platforms):

        dx = self.handle_input()

        # Horizontal movement
        self.rect.x += dx

        # Keep player inside the screen
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        # Vertical physics
        self.velocity_y += GRAVITY
        self.velocity_y = min(
            self.velocity_y,
            MAX_FALL_SPEED
        )

        self.rect.y += int(self.velocity_y)

        self.on_ground = False

        # Platform collision
        for platform in platforms:

            if self.rect.colliderect(platform):

                if self.velocity_y > 0:
                    self.rect.bottom = platform.top
                    self.velocity_y = 0
                    self.on_ground = True

                elif self.velocity_y < 0:
                    self.rect.top = platform.bottom
                    self.velocity_y = 0

    def draw(self, screen):

        # Pixel-art inspired character
        pygame.draw.rect(
            screen,
            (0, 220, 255),
            self.rect
        )

        # Character visor
        visor = pygame.Rect(
            self.rect.x + 5,
            self.rect.y + 8,
            20,
            8
        )

        pygame.draw.rect(
            screen,
            (255, 255, 255),
            visor
        )

        # Energy core
        pygame.draw.rect(
            screen,
            (150, 70, 255),
            (self.rect.x + 11, self.rect.y + 25, 8, 8)
        )
