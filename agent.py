import numpy as np
from const import WORLD_SIZE, EMPTY, FOOD
from map import Map

class Agent:
    def __init__(self, name, energy_budget, genome, energy_fn, starting_location=None):
        self.energy_budget = energy_budget
        self.name = name
        self.genome = genome
        self.energy_fn = energy_fn

        if starting_location:
            self.loc = starting_location
        else:
            self.loc = np.array([0, 0])
        
        self.history = [self.loc]

        self.speed = 1
        self.sight = 10

        self.target = None
        self.target_is_food = False

        self.acquired_food = 0

    def get_loc(self):
        return self.loc
    
    def get_history(self):
        return self.history
    
    def get_grid(self):
        gridX = np.floor(self.loc[0])
        gridY = np.floor(self.loc[1])
        return int(gridX), int(gridY)

    def _move_to_target(self, dt):
        assert self.target

        dx = self.target[0] - self.loc[0]
        dy = self.target[1] - self.loc[1]
        dist = np.sqrt(dx ** 2 + dy ** 2)

        if dist < self.speed:
            self.loc = self.target
        else:
            dx = (dx / dist) * self.speed
            dy = (dy / dist) * self.speed
            self.loc = (self.loc[0] + dx, self.loc[1] + dy)
        

    def _reached_target(self):
        if self.target is None:
            return True
        
        dist = np.sqrt((self.target[0] - self.loc[0])**2 + 
                (self.target[1] - self.loc[1])**2)
        return dist < 0.5

    def _closest_food_square(self, squares):
        min_dist = float('inf')
        closest = None
        for sq in squares:
            center = (sq[0] + 0.5, sq[1] + 0.5)
            dist = np.sqrt((center[0] - self.loc[0])**2 + 
                          (center[1] - self.loc[1])**2)
            if dist < min_dist:
                min_dist = dist
                closest = sq
        return closest
    
    def _interact_with_tile(self, map_obj : Map):
        gridX, gridY = self.get_grid()
        if map_obj.has_food((gridX, gridY)):
            self.acquired_food += 1
            self.target = None
            self.target_is_food = False
            map_obj.remove_food((gridX, gridY))

    def move(self, seen, dt, map_obj: Map):
        food_squares = [sq for sq in seen if map_obj.has_food(sq)]
        if len(food_squares) > 0:
            closest_food = self._closest_food_square(food_squares)
            self.target = (closest_food[0] + 0.5, closest_food[1] + 0.5)
            self.target_is_food = True
        
        else:
            if self.target is None or self._reached_target():
                self.target = (WORLD_SIZE - 0.5, self.loc[1])
                self.target_is_food = False
        
        self._move_to_target(dt)
        self._interact_with_tile(map_obj)