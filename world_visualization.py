import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

def display_grid(show: bool, grid_size: float, ax):
    if show:
        ax.set_xlim(-1, 1)
        ax.set_ylim(-1, 1)
        x_range = ax.get_xlim()
        y_range = ax.get_ylim()
        for row in np.arange(y_range[0], y_range[1], grid_size):
            for col in np.arange(x_range[0], x_range[1], grid_size):
                ax.add_patch(Rectangle((col, row), grid_size, grid_size, fill=None, edgecolor='gray', linestyle='--'))
    else:
        ax.patches.clear()
    plt.draw()

def add_text_label(ax, position: tuple, text: str, font_size: int, color: str) -> None:
    ax.text(position[0], position[1], text, fontsize=font_size, color=color)

path_trails = {}

def enable_path_trail(robot_id: str, color: str, trail_length: int = 100) -> None:
    path_trails[robot_id] = {'positions': [], 'color': color, 'trail_length': trail_length}

def update_path_trail(robot_id: str, position: np.ndarray, ax) -> None:
    if robot_id in path_trails:
        trail = path_trails[robot_id]
        trail['positions'].append(position)
        if len(trail['positions']) > trail['trail_length']:
            trail['positions'].pop(0)
        for pos in trail['positions']:
            ax.plot(pos[0], pos[1], 'o', color=trail['color'], markersize=2)
