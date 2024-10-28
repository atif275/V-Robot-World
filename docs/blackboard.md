Here’s an expanded and consolidated **Blackboard System** for Robotarium, designed to facilitate communication between robots and interaction with external modules.

### Blackboard System Overview

The **Blackboard System** is a shared data structure where robots and external modules can read and write information. It serves as a centralized communication hub, allowing robots to exchange data, post status updates, and retrieve commands or instructions. External modules (such as a command center) can interact with the robots by reading or writing to the blackboard.

### 1. **Post Data to the Blackboard**

Robots or external modules can post data to the blackboard under a specific key. This data could be sensor readings, task statuses, or other relevant information.

```python
def post_to_blackboard(key: str, value: any, robot_id: str = None) -> None:
    """
    Posts data to the blackboard under a specified key. The data can be associated with a specific robot or global.
    
    Parameters:
    - key: The identifier for the data being posted.
    - value: The data to be posted (can be any type: string, number, dictionary, etc.).
    - robot_id: (Optional) The identifier of the robot posting the data. If not provided, it will be global data.
    """
```

### 2. **Read Data from the Blackboard**

Robots or external modules can read data from the blackboard by specifying a key. Optionally, data can be retrieved for a specific robot or globally.

```python
def read_from_blackboard(key: str, robot_id: str = None) -> any:
    """
    Reads data from the blackboard based on a key. Optionally, reads data associated with a specific robot.
    
    Parameters:
    - key: The identifier for the data to be read.
    - robot_id: (Optional) The identifier of the robot for which data is being retrieved. If not provided, global data is read.
    
    Returns:
    - The value associated with the key, or None if the key is not found.
    """
```

### 3. **Remove Data from the Blackboard**

Data can be removed from the blackboard by specifying the key and optionally the robot ID if it's robot-specific data.

```python
def remove_from_blackboard(key: str, robot_id: str = None) -> None:
    """
    Removes data from the blackboard based on a key. Optionally, removes data specific to a robot.
    
    Parameters:
    - key: The identifier for the data to be removed.
    - robot_id: (Optional) The identifier of the robot whose data should be removed. If not provided, global data is removed.
    """
```

### 4. **Check if Data Exists on the Blackboard**

This method allows checking if data exists under a specific key on the blackboard, either globally or for a specific robot.

```python
def check_blackboard(key: str, robot_id: str = None) -> bool:
    """
    Checks if data exists on the blackboard for a specific key. Optionally, checks for data related to a specific robot.
    
    Parameters:
    - key: The identifier for the data to check.
    - robot_id: (Optional) The identifier of the robot for which data is being checked.
    
    Returns:
    - bool: True if data exists for the specified key, False otherwise.
    """
```

### 5. **List All Data on the Blackboard**

This method returns a dictionary of all the data currently stored on the blackboard. Optionally, it can return only data associated with a specific robot.

```python
def list_blackboard_data(robot_id: str = None) -> dict:
    """
    Lists all data currently stored on the blackboard. Optionally, returns only data related to a specific robot.
    
    Parameters:
    - robot_id: (Optional) The identifier of the robot for which data is being retrieved.
    
    Returns:
    - dict: A dictionary of all data currently on the blackboard.
    """
```

### 6. **Clear Blackboard Data**

Clears all data from the blackboard, either globally or for a specific robot.

```python
def clear_blackboard(robot_id: str = None) -> None:
    """
    Clears all data from the blackboard. Optionally clears only data associated with a specific robot.
    
    Parameters:
    - robot_id: (Optional) The identifier of the robot whose data should be cleared. If not provided, all global data is cleared.
    """
```

### 7. **Notify Changes to External Modules**

Whenever data is posted to or modified on the blackboard, external modules can subscribe to changes and be notified when specific keys are updated. This helps external systems like command centers stay updated on robot statuses.

```python
def subscribe_to_blackboard_updates(key: str, callback_function: callable) -> None:
    """
    Subscribes to updates for a specific key on the blackboard. Calls the provided function when the key is updated.
    
    Parameters:
    - key: The identifier of the data to monitor for updates.
    - callback_function: A function to call when the data for the specified key is updated.
    """
```

### Example Usage:

```python
# Robot posts data to the blackboard
post_to_blackboard(key="battery_status", value=80, robot_id="robot1")

# External module reads the battery status of robot1
battery_status = read_from_blackboard(key="battery_status", robot_id="robot1")

# Remove a specific piece of data
remove_from_blackboard(key="battery_status", robot_id="robot1")

# Check if data exists on the blackboard
exists = check_blackboard(key="task_status", robot_id="robot1")

# List all data for a specific robot
robot_data = list_blackboard_data(robot_id="robot1")

# Clear all data for a robot
clear_blackboard(robot_id="robot1")

# Subscribe to updates on task status
def task_status_updated(new_value):
    print(f"Task status updated: {new_value}")

subscribe_to_blackboard_updates(key="task_status", callback_function=task_status_updated)
```

### Consolidation Summary:

- **Posting and Reading Data**: Robots and external modules can post data to and read from the blackboard with `post_to_blackboard()` and `read_from_blackboard()`.
- **Removing and Checking Data**: Use `remove_from_blackboard()` to delete specific data and `check_blackboard()` to verify if data exists.
- **Listing and Clearing Data**: List all data with `list_blackboard_data()` and clear data with `clear_blackboard()`.
- **Notifications for Changes**: External modules can subscribe to changes in data with `subscribe_to_blackboard_updates()`.

This design allows a flexible and robust communication framework for sharing information between robots and external modules. Let me know if you'd like to further refine this system!

### Specific example of how this can be used

Agent-Driven Communication: Inter-module communication is facilitated by agents interacting through the blackboard system. Each module operates independently, using agents to post and claim requests via the blackboard.

Module-Specific Agents: Each module is equipped with agents responsible for both posting requests to the blackboard and reading requests intended for their own module. This creates a flexible system where modules can collaborate asynchronously.

CLI Module Example: The command-line interface (CLI) module posts requests, such as "display grid," to the blackboard. These requests are visible to other modules, enabling centralized communication and coordination.

World Visualization Example: The World Visualization module agent monitors the blackboard for relevant requests, such as "display grid." When it identifies a request directed at it, the agent claims the request and acts on it by adjusting the visualization (e.g., showing the grid).

#### Some demonstrtion code to illustrate the callflow:

```python
import time
import threading

# The Blackboard: A shared dictionary structure
blackboard = {}

# Function to post data to the blackboard
def post_to_blackboard(key: str, value: any, robot_id: str = None) -> None:
    global_key = key if robot_id is None else f"{robot_id}:{key}"
    blackboard[global_key] = value
    print(f"Posted to blackboard: {global_key} -> {value}")

# Function to read data from the blackboard
def read_from_blackboard(key: str, robot_id: str = None) -> any:
    global_key = key if robot_id is None else f"{robot_id}:{key}"
    return blackboard.get(global_key, None)

# Function to remove data from the blackboard
def remove_from_blackboard(key: str, robot_id: str = None) -> None:
    global_key = key if robot_id is None else f"{robot_id}:{key}"
    if global_key in blackboard:
        del blackboard[global_key]
        print(f"Removed from blackboard: {global_key}")

# Function to check if data exists on the blackboard
def check_blackboard(key: str, robot_id: str = None) -> bool:
    global_key = key if robot_id is None else f"{robot_id}:{key}"
    return global_key in blackboard

# Function to list all data on the blackboard
def list_blackboard_data(robot_id: str = None) -> dict:
    if robot_id:
        return {key.split(":", 1)[1]: value for key, value in blackboard.items() if key.startswith(f"{robot_id}:")}
    return blackboard

# Function to clear blackboard data
def clear_blackboard(robot_id: str = None) -> None:
    if robot_id:
        for key in list(blackboard.keys()):
            if key.startswith(f"{robot_id}:"):
                del blackboard[key]
        print(f"Cleared blackboard for {robot_id}")
    else:
        blackboard.clear()
        print("Cleared entire blackboard")

# Subscribe to changes on the blackboard
subscriptions = {}

def subscribe_to_blackboard_updates(key: str, callback_function: callable) -> None:
    subscriptions[key] = callback_function

# Agent for the CLI Module to post requests
def cli_module():
    while True:
        # Simulating a request being posted by the CLI module
        post_to_blackboard(key="visualization_request", value="show grid")
        time.sleep(5)

# Agent for the World Visualization Module to claim and act on requests
def world_visualization_module():
    while True:
        request = read_from_blackboard(key="visualization_request")
        if request == "show grid":
            print("World Visualization: Displaying grid")
            remove_from_blackboard(key="visualization_request")
        time.sleep(2)

# A simple callback function for subscriptions
def on_update(value):
    print(f"Subscription callback: Value updated -> {value}")

# Subscribe to updates on the visualization request
subscribe_to_blackboard_updates(key="visualization_request", callback_function=on_update)

# Create threads to simulate concurrent agent behavior
cli_thread = threading.Thread(target=cli_module)
visualization_thread = threading.Thread(target=world_visualization_module)

# Start the threads
cli_thread.start()
visualization_thread.start()

# Let the threads run for a while
time.sleep(20)

# Stop the threads after the demo
cli_thread.join()
visualization_thread.join()

```

#### Example of a Flask wrapper to enable a network interface to the blackboard:

Certainly! Below is an example of how you could create a Flask API wrapper around the blackboard system, allowing external modules and agents to interact with the blackboard over HTTP. This setup would allow other systems to interact with the blackboard via RESTful API calls.

### Flask Wrapper for the Blackboard System

First, install Flask if you haven't already:

```bash
pip install Flask
```

Here’s how you can create a Flask-based API around the blackboard:

```python
from flask import Flask, request, jsonify

# Initialize the Flask app
app = Flask(__name__)

# In-memory blackboard dictionary
blackboard = {}

# Function to post data to the blackboard
@app.route('/post', methods=['POST'])
def post_to_blackboard():
    data = request.json
    key = data.get('key')
    value = data.get('value')
    robot_id = data.get('robot_id', None)

    global_key = key if robot_id is None else f"{robot_id}:{key}"
    blackboard[global_key] = value

    return jsonify({"message": f"Posted to blackboard: {global_key} -> {value}"}), 200

# Function to read data from the blackboard
@app.route('/read', methods=['GET'])
def read_from_blackboard():
    key = request.args.get('key')
    robot_id = request.args.get('robot_id', None)

    global_key = key if robot_id is None else f"{robot_id}:{key}"
    value = blackboard.get(global_key)

    if value is None:
        return jsonify({"error": "Key not found"}), 404

    return jsonify({"key": global_key, "value": value}), 200

# Function to remove data from the blackboard
@app.route('/remove', methods=['DELETE'])
def remove_from_blackboard():
    data = request.json
    key = data.get('key')
    robot_id = data.get('robot_id', None)

    global_key = key if robot_id is None else f"{robot_id}:{key}"
    if global_key in blackboard:
        del blackboard[global_key]
        return jsonify({"message": f"Removed from blackboard: {global_key}"}), 200
    else:
        return jsonify({"error": "Key not found"}), 404

# Function to check if data exists on the blackboard
@app.route('/exists', methods=['GET'])
def check_blackboard():
    key = request.args.get('key')
    robot_id = request.args.get('robot_id', None)

    global_key = key if robot_id is None else f"{robot_id}:{key}"
    exists = global_key in blackboard

    return jsonify({"exists": exists}), 200

# Function to list all data on the blackboard
@app.route('/list', methods=['GET'])
def list_blackboard_data():
    robot_id = request.args.get('robot_id', None)
    if robot_id:
        result = {key.split(":", 1)[1]: value for key, value in blackboard.items() if key.startswith(f"{robot_id}:")}
    else:
        result = blackboard
    return jsonify(result), 200

# Function to clear blackboard data
@app.route('/clear', methods=['DELETE'])
def clear_blackboard():
    robot_id = request.json.get('robot_id', None)

    if robot_id:
        for key in list(blackboard.keys()):
            if key.startswith(f"{robot_id}:"):
                del blackboard[key]
        return jsonify({"message": f"Cleared blackboard for {robot_id}"}), 200
    else:
        blackboard.clear()
        return jsonify({"message": "Cleared entire blackboard"}), 200

# Run the Flask app
if __name__ == '__main__':
    app.run(debug=True)
```

### Explanation:

1. **Flask App Setup**:
   - We initialize a Flask app and set up routes corresponding to the core blackboard functions: posting, reading, removing, checking existence, listing, and clearing data.
   
2. **Routes**:
   - `POST /post`: Posts data to the blackboard. Expects a JSON payload with `key`, `value`, and an optional `robot_id`.
   - `GET /read`: Reads data from the blackboard based on the `key` and optional `robot_id`.
   - `DELETE /remove`: Removes data from the blackboard based on the `key` and optional `robot_id`.
   - `GET /exists`: Checks if a specific key exists on the blackboard.
   - `GET /list`: Lists all data on the blackboard, with optional filtering by `robot_id`.
   - `DELETE /clear`: Clears data from the blackboard either globally or for a specific `robot_id`.

3. **Global and Robot-Specific Data**:
   - Data is either global or robot-specific, managed by using a combined key of `robot_id:key` when necessary.
   
4. **Concurrency**:
   - Flask handles incoming requests and the blackboard dictionary can support multiple agents posting and retrieving data via HTTP requests.

### Example API Requests:

You can interact with the Flask blackboard API using any HTTP client (e.g., `curl`, Postman, Python `requests` module).

1. **Post Data to the Blackboard**:

```bash
curl -X POST http://127.0.0.1:5000/post -H "Content-Type: application/json" -d '{"key": "battery_status", "value": 80, "robot_id": "robot1"}'
```

2. **Read Data from the Blackboard**:

```bash
curl http://127.0.0.1:5000/read?key=battery_status&robot_id=robot1
```

3. **Remove Data from the Blackboard**:

```bash
curl -X DELETE http://127.0.0.1:5000/remove -H "Content-Type: application/json" -d '{"key": "battery_status", "robot_id": "robot1"}'
```

4. **Check if Data Exists on the Blackboard**:

```bash
curl http://127.0.0.1:5000/exists?key=battery_status&robot_id=robot1
```

5. **List All Data on the Blackboard**:

```bash
curl http://127.0.0.1:5000/list
```

6. **Clear Blackboard Data**:

```bash
curl -X DELETE http://127.0.0.1:5000/clear -H "Content-Type: application/json" -d '{"robot_id": "robot1"}'
```

### Conclusion:

This Flask wrapper allows external systems to interact with your blackboard over HTTP, making the system more modular and accessible. It provides all the core functionalities from your blackboard system while being easy to extend and integrate into larger systems.

Let me know if you'd like further customization or enhancements!

