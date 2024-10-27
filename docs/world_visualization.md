Here’s the complete **World Visualization Features** section, consolidated with all the requested functionalities, including grid display, text labels, path trails, and visibility controls for layers and robots.

### World Visualization Features

#### 1. **Display a Grid Pattern**

This method will display or hide a grid pattern over the world visualization, providing a reference for distance and movement.

```python
def display_grid(show: bool, grid_size: float) -> None:
    """
    Toggles the display of a grid pattern on the world visualization.
    
    Parameters:
    - show: A boolean indicating whether to show or hide the grid.
    - grid_size: The size of each grid cell, represented as a float.
    """
```

#### 2. **Add Text Labels**

Text labels can be added to specific points in the world for annotation purposes, such as labeling landmarks or important locations.

```python
def add_text_label(position: tuple, text: str, font_size: int, color: str) -> None:
    """
    Adds a text label at a specified position in the world.
    
    Parameters:
    - position: A tuple (x, y) representing the coordinates of the label.
    - text: The string of text to be displayed.
    - font_size: The font size of the label text.
    - color: The color of the text label.
    """
```

#### 3. **Customizable Path Trails**

Robots can drop markers as they move, leaving customizable trails that can be colored and configured for length.

##### a. **Enable Path Trails for a Robot**

```python
def enable_path_trail(robot_id: str, color: str, trail_length: int = 100) -> None:
    """
    Enables the path trail feature for the robot, allowing it to leave markers as it moves.
    
    Parameters:
    - robot_id: The identifier of the robot.
    - color: The color of the path trail.
    - trail_length: The maximum number of markers in the trail (default is 100). 
      When the limit is reached, older markers will be removed (FIFO).
    """
```

##### b. **Disable Path Trails for a Robot**

```python
def disable_path_trail(robot_id: str) -> None:
    """
    Disables the path trail feature for the robot.
    
    Parameters:
    - robot_id: The identifier of the robot.
    """
```

#### 4. **Visibility Control for Layers**

##### a. **Show a Layer and All Objects**

This method will show a specific layer and all the objects contained in that layer.

```python
def show_layer(layer_name: str) -> None:
    """
    Shows a specified layer and all the geometric features or objects contained within it.
    
    Parameters:
    - layer_name: The name of the layer to be shown.
    """
```

##### b. **Hide a Layer and All Objects**

This method will hide a specific layer and all the objects contained in that layer.

```python
def hide_layer(layer_name: str) -> None:
    """
    Hides a specified layer and all the geometric features or objects contained within it.
    
    Parameters:
    - layer_name: The name of the layer to be hidden.
    """
```

#### 5. **Visibility Control for Robots**

##### a. **Hide All Robots or a Single Robot**

This method will hide either all robots or a single robot if the robot ID is specified.

```python
def hide_robot(robot_id: str = None) -> None:
    """
    Hides a single robot if the robot_id is provided, or hides all robots if no robot_id is specified.
    
    Parameters:
    - robot_id: (Optional) The identifier of the robot to hide. If not provided, all robots will be hidden.
    """
```

##### b. **Show All Robots or a Single Robot**

This method will show either all robots or a single robot if the robot ID is specified.

```python
def show_robot(robot_id: str = None) -> None:
    """
    Shows a single robot if the robot_id is provided, or shows all robots if no robot_id is specified.
    
    Parameters:
    - robot_id: (Optional) The identifier of the robot to show. If not provided, all robots will be shown.
    """
```

### Example Usage:

```python
# Display a grid with 10x10 cells
display_grid(show=True, grid_size=10.0)

# Add a text label at a specific location
add_text_label(position=(50, 50), text="Hospital", font_size=12, color="red")

# Enable path trail for a robot with a blue color and a trail length of 200 markers
enable_path_trail(robot_id="robot1", color="blue", trail_length=200)

# Disable the path trail for the robot
disable_path_trail(robot_id="robot1")

# Show a specific layer (e.g., Roads) and all its objects
show_layer(layer_name="Roads")

# Hide a specific layer (e.g., Landmarks) and all its objects
hide_layer(layer_name="Landmarks")

# Hide all robots in the world
hide_robot()

# Show a single robot by specifying its ID
show_robot(robot_id="robot1")
```

### Consolidation Summary:

- **Grid Pattern Display**: Control over displaying a grid pattern on the world.
- **Text Labels**: Methods to add customizable text labels in the world.
- **Path Trails**: Methods to enable or disable robot path trails with color and length customization.
- **Layer Visibility**: Control the visibility of layers and their objects with `show_layer()` and `hide_layer()`.
- **Robot Visibility**: Control the visibility of robots (all or individual) with `show_robot()` and `hide_robot()`.

This provides full control over the visual aspects of the world in Robotarium, allowing for a flexible and dynamic visualization environment. Let me know if you need further adjustments!