# entities/obstacle.py

from entities.base_entity import BaseEntity


class Obstacle(BaseEntity):
    def __init__(self, x, y, size):
        super().__init__(x, y, size, size, (100, 100, 100))