Here’s an expanded version of the **Command-Line Console** API, which allows issuing commands like hiding/showing layers and robots, pausing, recording, and controlling grid visibility. I'll also include methods for listing available commands and layers.

### Command-Line Console Overview

The **Command-Line Console** allows users to issue real-time commands to control the simulation environment. These commands enable direct interaction with the world and robots, providing flexibility for testing and managing the simulation.

### 1. **Hide/Show Layer Commands**

These commands allow the user to hide or show specific layers in the world, such as "Landmarks" or "Roads."

```python
def hide_layer_console(layer_name: str) -> None:
    """
    Command to hide a specified layer and all its objects.
    
    Parameters:
    - layer_name: The name of the layer to hide.
    """
```

```python
def show_layer_console(layer_name: str) -> None:
    """
    Command to show a specified layer and all its objects.
    
    Parameters:
    - layer_name: The name of the layer to show.
    """
```

### 2. **Hide/Show Robot Commands**

These commands allow the user to hide or show all robots or a specific robot by ID.

```python
def hide_robot_console(robot_id: str = None) -> None:
    """
    Command to hide a single robot if robot_id is provided, or hide all robots if no robot_id is specified.
    
    Parameters:
    - robot_id: (Optional) The ID of the robot to hide. If not provided, all robots will be hidden.
    """
```

```python
def show_robot_console(robot_id: str = None) -> None:
    """
    Command to show a single robot if robot_id is provided, or show all robots if no robot_id is specified.
    
    Parameters:
    - robot_id: (Optional) The ID of the robot to show. If not provided, all robots will be shown.
    """
```

### 3. **Pause/Resume Simulation**

This command allows the user to pause and resume the simulation.

```python
def pause_simulation() -> None:
    """
    Command to pause the simulation.
    """
```

```python
def resume_simulation() -> None:
    """
    Command to resume the simulation after it has been paused.
    """
```

### 4. **Start/Stop Recording**

These commands allow the user to start and stop recording the simulation for future playback or analysis.

```python
def start_recording() -> None:
    """
    Command to start recording the simulation.
    """
```

```python
def stop_recording() -> None:
    """
    Command to stop recording the simulation.
    """
```

### 5. **Show/Hide Grid**

These commands control the visibility of the grid pattern in the simulation.

```python
def show_grid_console(grid_size: float) -> None:
    """
    Command to show a grid pattern with a specified grid size.
    
    Parameters:
    - grid_size: The size of the grid cells.
    """
```

```python
def hide_grid_console() -> None:
    """
    Command to hide the grid pattern in the simulation.
    """
```

### 6. **List Available Layers**

This command lists all the layers currently available in the world.

```python
def list_layers() -> list:
    """
    Command to list all layers in the world.
    
    Returns:
    - list: A list of layer names available in the world.
    """
```

### 7. **List All Available Commands**

This command lists all available commands that can be issued from the console.

```python
def list_commands() -> list:
    """
    Command to list all available commands that can be issued from the command-line console.
    
    Returns:
    - list: A list of all available command names.
    """
```

### Example Usage:

```python
# Show the grid with 10x10 cells
show_grid_console(grid_size=10.0)

# Hide the grid
hide_grid_console()

# Hide the "Landmarks" layer
hide_layer_console(layer_name="Landmarks")

# Show the "Roads" layer
show_layer_console(layer_name="Roads")

# Hide all robots
hide_robot_console()

# Show a specific robot
show_robot_console(robot_id="robot1")

# Pause and resume simulation
pause_simulation()
resume_simulation()

# Start and stop recording
start_recording()
stop_recording()

# List all available layers
layers = list_layers()

# List all available commands
commands = list_commands()
```

### Consolidation Summary:

- **Layer Control**: Commands for hiding or showing specific layers with `hide_layer_console()` and `show_layer_console()`.
- **Robot Control**: Commands for hiding or showing all robots or a single robot with `hide_robot_console()` and `show_robot_console()`.
- **Simulation Control**: Commands for pausing/resuming the simulation with `pause_simulation()` and `resume_simulation()`.
- **Recording Control**: Commands for starting/stopping recording with `start_recording()` and `stop_recording()`.
- **Grid Control**: Commands to show or hide the grid with `show_grid_console()` and `hide_grid_console()`.
- **List Commands**: `list_layers()` to list available layers and `list_commands()` to list all available console commands.

This command-line console allows for easy, real-time control of the world, robots, and simulation behavior. Let me know if you'd like to add more functionalities!