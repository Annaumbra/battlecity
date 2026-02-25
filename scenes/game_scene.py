# scenes/game_scene.py

import pygame
from scenes.base_scene import BaseScene
from scenes.victory_scene import VictoryScene
from scenes.defeat_scene import DefeatScene
from core import settings


class GameScene(BaseScene):
    def __init__(self, game):
        super().__init__(game)
        self.font = pygame.font.SysFont(None, 36)
        self.timer = 0

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                from scenes.menu_scene import MenuScene
                self.game.change_scene(MenuScene(self.game))

    def update(self, dt):
        self.timer += dt

        # Demo logic:
        # After 10 seconds → victory
        if self.timer > 10000:
            self.game.change_scene(VictoryScene(self.game))

    def draw(self, screen):
        screen.fill((30, 30, 30))

        text = self.font.render("Game Running...", True, settings.WHITE)
        screen.blit(text, (300, 280))