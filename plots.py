import matplotlib.pyplot as plt
from const import EMPTY, FOOD
from agent import Agent
from map import Map
import numpy as np

def plot_map(map_obj):
    plt.figure(figsize=(8, 8))
    cmap = plt.cm.colors.ListedColormap(['white', 'orange'])
    plt.imshow(map_obj.grid, cmap=cmap, interpolation='nearest')
    plt.colorbar(ticks=[EMPTY, FOOD], label='Cell Type')
    plt.title('Map - Food Locations')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.grid(True, alpha=0.3)
    plt.show()

def plot_vision(map_obj : Map, agent : Agent):
    """Plot the map with vision area highlighted and optionally agent location."""
    plt.figure(figsize=(8, 8))

    # Create a copy of the grid for visualization
    display_grid = map_obj.grid.copy()

    seen = map_obj.vision(agent.loc, agent.sight)
    agent_loc = agent.get_grid()

    # Create overlay for seen cells (value 2)
    if seen:
        rows, cols = zip(*[(y, x) for x, y in seen])
        overlay = np.zeros_like(display_grid)
        overlay[rows, cols] = 1

        # Show base map
        cmap_base = plt.cm.colors.ListedColormap(['white', 'orange'])
        plt.imshow(display_grid, cmap=cmap_base, interpolation='nearest', alpha=0.7)

        # Overlay vision area in light blue
        cmap_vision = plt.cm.colors.ListedColormap(['none', 'lightblue'])
        plt.imshow(overlay, cmap=cmap_vision, interpolation='nearest', alpha=0.4)
    else:
        cmap = plt.cm.colors.ListedColormap(['white', 'orange'])
        plt.imshow(display_grid, cmap=cmap, interpolation='nearest')

    # Mark agent location if provided
    if agent_loc:
        plt.plot(agent_loc[0], agent_loc[1], 'ro', markersize=3, label='Agent')
        plt.legend()

    plt.colorbar(ticks=[EMPTY, FOOD], label='Cell Type')
    plt.title('Map - Vision Area')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.grid(True, alpha=0.3)
    plt.show()