
import pygame

from game.settings import (
    PLAYER_SPEED,
    PLAYER_ACCELERATION,
    PLAYER_FRICTION,
    PLAYER_JUMP,
    DOUBLE_JUMP,
    GRAVITY,
    MAX_FALL_SPEED,
    WIDTH,
    RESPAWN_Y
)


class Player:

    def __init__(self, x, y):

        self.spawn_x = x
        self.spawn_y = y

        self.rect = pygame.Rect(x, y, 30, 42)

        self.velocity_x = 0
        self.velocity_y = 0

        self.on_ground = False
        self.jumps_remaining = 2

        self.facing_right = True

    def handle_input(self):

        keys = pygame.key.get_pressed()

        direction = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            direction -= 1

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            direction += 1

        # Smooth acceleration
        if direction != 0:

            self.velocity_x += (
                direction * PLAYER_ACCELERATION
            )

            self.facing_right = direction > 0

        else:

            self.velocity_x *= PLAYER_FRICTION

        self.velocity_x = max(
            -PLAYER_SPEED,
            min(PLAYER_SPEED, self.velocity_x)
        )

    def jump(self):

        if self.jumps_remaining > 0:

            if self.jumps_remaining == 2:
                self.velocity_y = PLAYER_JUMP

            else:
                self.velocity_y = DOUBLE_JUMP

            self.jumps_remaining -= 1

    def update(self, platforms):

        self.handle_input()

        # Horizontal movement
        self.rect.x += int(self.velocity_x)

        for platform in platforms:

            if self.rect.colliderect(platform):

                if self.velocity_x > 0:
                    self.rect.right = platform.left

                elif self.velocity_x < 0:
                    self.rect.left = platform.right

                self.velocity_x = 0

        # Apply gravity
        self.velocity_y += GRAVITY

        self.velocity_y = min(
            self.velocity_y,
            MAX_FALL_SPEED
        )

        # Vertical movement
        self.rect.y += int(self.velocity_y)

        self.on_ground = False

        for platform in platforms:

            if self.rect.colliderect(platform):

                if self.velocity_y > 0:

                    self.rect.bottom = platform.top

                    self.velocity_y = 0
                    self.on_ground = True
                    self.jumps_remaining = 2

                elif self.velocity_y < 0:

                    self.rect.top = platform.bottom

                    self.velocity_y = 0

        # Screen boundaries
        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WIDTH, self.rect.right)

        # Respawn
        if self.rect.top > RESPAWN_Y:
            self.respawn()

    def respawn(self):

        self.rect.topleft = (
            self.spawn_x,
            self.spawn_y
        )

        self.velocity_x = 0
        self.velocity_y = 0

        self.jumps_remaining = 2

    def draw(self, screen):

        pygame.draw.rect(
            screen,
            (0, 220, 255),
            self.rect
        )

        pygame.draw.rect(
            screen,
            (255, 255, 255),
            (
                self.rect.x + 5,
                self.rect.y + 8,
                20,
                8
            )
        )

        pygame.draw.rect(
            screen,
            (150, 70, 255),
            (
                self.rect.x + 11,
                self.rect.y + 25,
                8,
                8
            )
        )
