from map import Map
from agent import Agent
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from const import EMPTY, FOOD
import numpy as np

class Sim:
    def __init__(self, 
                 map : Map, 
                 agents : list[Agent], 
                 timesteps : int, 
                 dt : float):
        self.agents = agents
        self.map = map
        self.timesteps = timesteps
        self.dt = dt
    
    def generate_frame(self):
        """Generate a frame showing all agents and their vision areas."""
        # Copy the base grid
        grid = self.map.grid.copy()

        # Create overlay for all vision areas
        overlay = np.zeros_like(grid)

        # Collect all agent locations
        agent_locs = []

        for agent in self.agents:
            # Get vision for this agent
            agent_seen = self.map.vision(agent.loc, agent.sight)

            # Add to overlay
            if agent_seen:
                rows, cols = zip(*[(y, x) for x, y in agent_seen])
                overlay[rows, cols] = 1

            # Store agent location
            agent_locs.append(agent.loc)

        return {
            'grid': grid,
            'overlay': overlay,
            'agent_locs': agent_locs
        }


    def create_video(self, frames, video_name="sim.mp4", fps=10):
        """Create a video from frames showing all agents and their vision."""
        fig, ax = plt.subplots(figsize=(10, 10))

        def update_frame(frame_idx):
            ax.clear()
            frame_data = frames[frame_idx]

            # Plot base map
            cmap_base = plt.cm.colors.ListedColormap(['white', 'orange'])
            ax.imshow(frame_data['grid'], cmap=cmap_base, interpolation='nearest', alpha=0.7)

            # Overlay vision areas
            cmap_vision = plt.cm.colors.ListedColormap(['none', 'lightblue'])
            ax.imshow(frame_data['overlay'], cmap=cmap_vision, interpolation='nearest', alpha=0.4)

            # Plot all agents
            if frame_data['agent_locs']:
                agent_xs = [loc[0] for loc in frame_data['agent_locs']]
                agent_ys = [loc[1] for loc in frame_data['agent_locs']]
                ax.plot(agent_xs, agent_ys, 'ro', markersize=3, label=f'Agents ({len(frame_data["agent_locs"])})')

            ax.set_xlabel('X')
            ax.set_ylabel('Y')
            ax.set_title(f'Simulation - Timestep {frame_idx}')
            ax.grid(True, alpha=0.3)
            ax.legend()

        anim = animation.FuncAnimation(fig, update_frame, frames=len(frames), interval=1000/fps)
        anim.save(video_name, writer='ffmpeg', fps=fps)
        plt.close()
        print(f"Video saved to {video_name}")

    def run_sim(self, disp = False):
        if disp:
            frames = []

        for i in range(self.timesteps):
            t = i * self.dt
            for agent in self.agents:
                agent_seen = self.map.vision(agent.loc, agent.sight)
                agent.move(agent_seen, self.dt, self.map)
                
            if disp:
                frames.append(self.generate_frame())

        if disp:
            self.create_video(frames)