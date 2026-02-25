# systems/collision_system.py


class CollisionSystem:

    @staticmethod
    def handle_player_obstacles(player, obstacles):
        for obstacle in obstacles:
            if player.rect.colliderect(obstacle.rect):
                # Simple solution: stop movement by pushing player back
                if player.rect.right > obstacle.rect.left and player.rect.left < obstacle.rect.left:
                    player.rect.right = obstacle.rect.left

                if player.rect.left < obstacle.rect.right and player.rect.right > obstacle.rect.right:
                    player.rect.left = obstacle.rect.right

                if player.rect.bottom > obstacle.rect.top and player.rect.top < obstacle.rect.top:
                    player.rect.bottom = obstacle.rect.top

                if player.rect.top < obstacle.rect.bottom and player.rect.bottom > obstacle.rect.bottom:
                    player.rect.top = obstacle.rect.bottom

    @staticmethod
    def handle_bullet_enemy(player, enemies):
        for bullet in player.bullets[:]:
            for enemy in enemies[:]:
                if bullet.rect.colliderect(enemy.rect):
                    player.bullets.remove(bullet)
                    enemies.remove(enemy)
                    break