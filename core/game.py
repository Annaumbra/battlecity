# core/game.py

import pygame
from core import settings
from core.logger import Logger


class Game:
    def __init__(self, start_scene):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT)
        )
        pygame.display.set_caption(settings.TITLE)

        self.clock = pygame.time.Clock()
        self.running = True
        self.current_scene = start_scene

        Logger.log("Game initialized")

    def change_scene(self, new_scene):
        self.current_scene = new_scene
        Logger.log("Scene changed")

    def run(self):
        Logger.log("Game started")

        while self.running:
            dt = self.clock.tick(settings.FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                self.current_scene.handle_event(event)

            self.current_scene.update(dt)
            self.current_scene.draw(self.screen)

            pygame.display.flip()

        pygame.quit()
        Logger.log("Game closed")