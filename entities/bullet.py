# entities/bullet.py

from entities.base_entity import BaseEntity
from core import settings


class Bullet(BaseEntity):
    def __init__(self, x, y):
        super().__init__(
            x - settings.BULLET_SIZE // 2,
            y,
            settings.BULLET_SIZE,
            settings.BULLET_SIZE,
            (255, 255, 0),
        )
        self.speed = settings.BULLET_SPEED

    def update(self, dt):
        self.rect.y -= self.speed