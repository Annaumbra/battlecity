from core.game import Game
from scenes.menu_scene import MenuScene

if __name__ == "__main__":
    game = Game(None)
    game.change_scene(MenuScene(game))
    game.run()