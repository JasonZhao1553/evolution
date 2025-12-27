from map import Map, gen_food_randomly
from agent import Agent
from simulation import Sim
from plots import plot_vision, plot_map

MAP_SIZE = 100
food_coords = gen_food_randomly(MAP_SIZE, 20)
map = Map(MAP_SIZE, food_coords)

plot_map(map)
loc = (0.5, 25.5)

agent = Agent("agent0", 100, None, None, loc)
sim = Sim(map, [agent], 40, 1)
seen = map.vision(loc, agent.sight)
sim.run_sim(disp=True)


