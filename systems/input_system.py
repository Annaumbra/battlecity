# systems/input_system.py

import pygame


class InputSystem:

    @staticmethod
    def handle_player_input(player):
        keys = pygame.key.get_pressed()

        player.handle_input(keys)

        if keys[pygame.K_SPACE]:
            player.shoot()