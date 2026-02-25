# scenes/defeat_scene.py

import pygame
from scenes.base_scene import BaseScene
from core import settings


class DefeatScene(BaseScene):
    def __init__(self, game):
        super().__init__(game)
        self.font = pygame.font.SysFont(None, 48)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            from scenes.menu_scene import MenuScene
            self.game.change_scene(MenuScene(self.game))

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.fill((120, 0, 0))

        text = self.font.render("Defeat! Press any key", True, settings.WHITE)
        screen.blit(text, (220, 280))