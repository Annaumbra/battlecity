# entities/player.py

import pygame
from entities.base_entity import BaseEntity
from core import settings
from entities.bullet import Bullet


class Player(BaseEntity):
    def __init__(self, x, y):
        super().__init__(
            x,
            y,
            settings.PLAYER_SIZE,
            settings.PLAYER_SIZE,
            (0, 200, 0),
        )
        self.speed = settings.PLAYER_SPEED
        self.bullets = []
        self.shoot_cooldown = 0

    def handle_input(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
        if keys[pygame.K_UP]:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y += self.speed

    def shoot(self):
        if self.shoot_cooldown <= 0:
            bullet = Bullet(self.rect.centerx, self.rect.top)
            self.bullets.append(bullet)
            self.shoot_cooldown = 500  # milliseconds

    def update(self, dt):
        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt

        for bullet in self.bullets:
            bullet.update(dt)

    def draw(self, screen):
        super().draw(screen)

        for bullet in self.bullets:
            bullet.draw(screen)