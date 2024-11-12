# Console Application for 2D Multi-Robot Simulation

**Goal**: To create an interactive console application to control a 2D multi-robot simulation with structured commands for managing robots, environment, and visualization.

#### Command Structure
- **Overall Approach**: Use an "object-verb" hierarchy for commands, keeping them intuitive and consistent.

#### Objects and Commands

1. **World (Simulation Control)**
   - **`world start`**: Begin the simulation.
   - **`world stop`**: End the simulation.
   - **`world reset`**: Clear all objects and return the simulation to its initial state.
   - **`world load [path]`**: Load a program file from a specified path.
   - **`world run`**: Resume the simulation if paused.
   - **`world step [n]`**: Advance the simulation by `n` time ticks.
   - **`world step [n]m`**: Advance the simulation by `n` minutes.

2. **Visualization (View Management)**
   - **`viz clear`**: Clears all visualization elements.
   - **`viz grid show` / `viz grid hide`**: Toggle the visibility of the grid.
   - **`viz grid fine` / `viz grid medium` / `viz grid coarse`**: Adjust grid granularity.
   - **`viz paths show` / `viz paths hide`**: Toggle visibility of robot paths.
   - **`viz feature show [feature_name]` / `viz feature hide [feature_name]`**: Show or hide specific features (e.g., specific obstacles).
   - **`viz background show` / `viz background hide`**: Toggle the background visibility.
   - **`viz background load [file_name]`**: Load a background image from a file.

3. **Robots (Individual Robot Controls)**
   - **Dynamic Registration**: Each robot can register its own commands upon initialization. The structure is `robot [name] command`.
   - **Example Commands**:
     - **`robot1 move to 5,7`**: Move robot1 to specified coordinates.
     - **`robot2 forward 10`**: Move robot2 forward by 10 units.
   - **Control Flexibility**: Each robot has its own set of instructions, allowing for unique commands per robot.

4. **Additional Utility Commands**
   - **`quit`**: Exit the console application.
   - **`history`**: Display past commands with the option to rerun commands by reference number, similar to Unix shell history.

---

#### Implementation Notes
- **Modularity**: Each command is structured around objects (`world`, `viz`, `robot`), making it straightforward to add or update commands for specific parts of the simulation.
- **PromptToolkit**: Suggested library for handling interactive prompts, autocompletion, command history, and multi-line editing.
  
#### Future Features and Iterations
- **Executive Agent**: Consider a "master" control agent that manages and sequences tasks for multiple robots and monitors overall simulation status.
- **Complex Navigation**: Implement sophisticated pathfinding, obstacle avoidance, and real-time updates.
- **Expanding Command Options**: Start with essential commands and gradually expand as new needs or features are identified.

---

### Console Application Design for Multi-Robot Simulation Control

#### 1. Python Library: `PromptToolkit`

We will use the `PromptToolkit` library to develop an interactive command-line interface. This library is ideal because it supports features like:
- **Autocompletion** for command inputs.
- **Command history** to view and rerun previous commands.
- **Multi-line editing** for complex commands.
- **Syntax highlighting** to make command responses more readable.

To install it:
```python
pip install prompt_toolkit
```

#### 2. Example of Python Code to Implement Commands

Here’s a basic structure for our console application:

```python
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter

# Commands completer
command_completer = WordCompleter([
    'world start', 'world stop', 'world reset', 'world load',
    'viz clear', 'viz grid show', 'viz grid hide', 'viz paths show', 'viz paths hide',
    'robot1 move', 'robot2 forward', 'quit', 'history'
])

# Mock objects for simulation
class World:
    def start(self):
        print("Simulation started.")
    
    def stop(self):
        print("Simulation stopped.")
    
    def reset(self):
        print("Simulation reset.")

    def load(self, path):
        print(f"Loaded program from {path}")

class Visualization:
    def clear(self):
        print("Cleared all visualization elements.")
    
    def grid_show(self):
        print("Grid shown.")

    def grid_hide(self):
        print("Grid hidden.")

class Robot:
    def __init__(self, name):
        self.name = name

    def move_to(self, x, y):
        print(f"{self.name} moving to ({x}, {y})")

# Initialize objects
world = World()
viz = Visualization()
robot1 = Robot("Robot1")
robot2 = Robot("Robot2")

# Command history
history = []

def execute_command(command):
    history.append(command)
    if command == 'world start':
        world.start()
    elif command == 'world stop':
        world.stop()
    elif command == 'world reset':
        world.reset()
    elif command.startswith('world load'):
        _, _, path = command.split(maxsplit=2)
        world.load(path)
    elif command == 'viz clear':
        viz.clear()
    elif command == 'viz grid show':
        viz.grid_show()
    elif command == 'viz grid hide':
        viz.grid_hide()
    elif command.startswith('robot1 move'):
        _, _, coords = command.split(maxsplit=2)
        x, y = map(int, coords.split(','))
        robot1.move_to(x, y)
    elif command == 'quit':
        print("Exiting...")
        return False
    elif command == 'history':
        for i, cmd in enumerate(history):
            print(f"{i}: {cmd}")
    else:
        print("Unknown command.")
    return True
```

#### 3. Implementing Commands for World, Visualization, and Robot Agents

Each object (`world`, `viz`, `robot`) can have methods corresponding to the commands. Here’s a breakdown:

- **World**: Commands like `start`, `stop`, `reset`, and `load` are methods on the `World` class.
  - `start()`: Begins the simulation.
  - `stop()`: Ends the simulation.
  - `reset()`: Resets the simulation.
  - `load(path)`: Loads a simulation script from a file.

- **Visualization (viz)**: Commands to control visibility and appearance.
  - `clear()`: Clears all visualization elements.
  - `grid_show()`: Shows the grid.
  - `grid_hide()`: Hides the grid.

- **Robots**: Each robot is an instance of the `Robot` class with unique commands.
  - `move_to(x, y)`: Moves the robot to a specified coordinate.

#### 4. Building Basic Console Commands (`history`, `quit`)

- **History Command**: Stores previous commands in a list and displays them when `history` is called.
- **Quit Command**: Stops the interactive session.

#### 5. Running the Console with `PromptToolkit`

Now we’ll integrate the command execution into a loop:

```python
def main():
    session = PromptSession(completer=command_completer)
    
    while True:
        try:
            command = session.prompt("> ")
            if not execute_command(command):
                break
        except (KeyboardInterrupt, EOFError):
            print("Exiting...")
            break

if __name__ == "__main__":
    main()
```
