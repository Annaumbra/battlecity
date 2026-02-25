# scenes/menu_scene.py

import pygame
from scenes.base_scene import BaseScene
from scenes.game_scene import GameScene
from core import settings


class MenuScene(BaseScene):
    def __init__(self, game):
        super().__init__(game)
        self.font = pygame.font.SysFont(None, 48)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self.game.change_scene(GameScene(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill(settings.BLACK)

        title = self.font.render("Battle City Remake", True, settings.WHITE)
        start = self.font.render("Press ENTER to Start", True, settings.WHITE)

        screen.blit(title, (200, 200))
        screen.blit(start, (220, 300))