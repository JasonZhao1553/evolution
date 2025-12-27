import numpy as np
import matplotlib.pyplot as plt
from const import EMPTY, FOOD

np.random.seed(0)

def gen_food_randomly(size, N):
    """Generate N unique random food coordinates within a size x size grid."""
    indices = np.random.choice(size * size, N, replace=False)
    rows = indices // size
    cols = indices % size
    return list(zip(rows, cols))


class Map:
    def __init__ (self, size : float, foodnodes : int):
        self.map_size = size
        self.grid = np.zeros( (size, size))
        rows, cols = zip(*foodnodes)
        self.grid[rows, cols] = FOOD
    
    def has_food(self, coord):
        x, y = coord
        return self.grid[y][x] == FOOD
    
    def remove_food(self, coord):
        x, y = coord
        self.grid[y][x] = EMPTY
    
    def clip_border(self, coord):
        x, y = coord
        if x < 0:
            x = 0
        if y < 0:
            y = 0
        
        if x >= self.map_size:
            x = self.map_size - 1
        
        if y >= self.map_size:
            y = self.map_size - 1
        
        return (x, y)
    
    def vision(self, loc, vision_radius):
        locX, locY = loc

        minX, maxX = int(np.floor(locX - vision_radius)), int(np.ceil(locX + vision_radius))
        minY, maxY = int(np.floor(locY - vision_radius)), int(np.ceil(locY + vision_radius))

        minX, minY = self.clip_border((minX, minY))
        maxX, maxY = self.clip_border((maxX, maxY))

        seen = []

        for x in range(minX, maxX + 1):
            for y in range(minY, maxY + 1):
                assert x >= 0 and y >= 0 and x < self.map_size and y < self.map_size
                grid_centerX, grid_centerY = x + 0.5, y + 0.5

                if ((grid_centerX - locX) ** 2 + (grid_centerY - locY) ** 2) < vision_radius ** 2:
                    seen.append((x, y))
        return seen
    

