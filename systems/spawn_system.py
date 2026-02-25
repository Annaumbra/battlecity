# systems/spawn_system.py

import random
from factory.enemy_factory import EnemyFactory
from core import settings


class SpawnSystem:

    def __init__(self):
        self.spawn_timer = 0
        self.spawn_delay = 3000  # 3 seconds

    def update(self, dt, enemies):
        self.spawn_timer += dt

        if self.spawn_timer >= self.spawn_delay:
            self.spawn_timer = 0

            x = random.randint(0, settings.SCREEN_WIDTH - settings.ENEMY_SIZE)
            enemy = EnemyFactory.create_enemy("basic", x, 50)
            enemies.append(enemy)