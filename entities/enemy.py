# entities/enemy.py

from entities.base_entity import BaseEntity
from core import settings


class Enemy(BaseEntity):
    def __init__(self, x, y):
        super().__init__(
            x,
            y,
            settings.ENEMY_SIZE,
            settings.ENEMY_SIZE,
            (200, 0, 0),
        )
        self.speed = settings.ENEMY_SPEED
        self.direction = 1  # 1 = right, -1 = left

    def update(self, dt):
        self.rect.x += self.speed * self.direction

        # Change direction at screen edge
        if self.rect.right >= settings.SCREEN_WIDTH:
            self.direction = -1
        if self.rect.left <= 0:
            self.direction = 1