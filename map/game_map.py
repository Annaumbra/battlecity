# map/game_map.py

from entities.obstacle import Obstacle


class GameMap:
    def __init__(self, map_data, tile_size):
        self.tile_size = tile_size
        self.obstacles = []

        self._create_map(map_data)

    def _create_map(self, map_data):
        for row_index, row in enumerate(map_data):
            for col_index, tile in enumerate(row):
                if tile == "#":
                    x = col_index * self.tile_size
                    y = row_index * self.tile_size
                    obstacle = Obstacle(x, y, self.tile_size)
                    self.obstacles.append(obstacle)

    def update(self, dt):
        pass  # Map itself doesn't move

    def draw(self, screen):
        for obstacle in self.obstacles:
            obstacle.draw(screen)

    def get_obstacles(self):
        return self.obstacles