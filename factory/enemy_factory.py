# factory/enemy_factory.py

from entities.enemy import Enemy


class EnemyFactory:

    @staticmethod
    def create_enemy(enemy_type, x, y):
        if enemy_type == "basic":
            return Enemy(x, y)

        # You can add more types later
        # if enemy_type == "fast":
        #     return FastEnemy(x, y)

        raise ValueError(f"Unknown enemy type: {enemy_type}")