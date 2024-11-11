# **JSON-Based Blackboard System for Robotics Coordination**

## **1. Introduction**
The JSON-based blackboard system facilitates collaboration among multiple agents in a robotics environment. Inspired by blackboard systems used in artificial intelligence, this design uses a shared memory approach where various agents (such as executive agents, planners, and robots) can read, write, and update information in a structured and accessible format. The system is designed to be flexible, using JSON for message structuring and HTTP-based communication, with a central server to handle task assignments, task lifecycle management, and concurrent access.

## **2. Core Components**

### **2.1 Blackboard Server**
The blackboard server is the heart of the system, acting as a repository for all task data. Built using a web framework such as Flask or FastAPI, the server handles HTTP requests that allow agents to post new tasks, retrieve existing tasks, update task statuses, and delete tasks once completed. With additional enhancements, the server can also support database-driven persistence, ensuring task continuity across sessions.

### **2.2 Task Management Module**
Tasks are structured in JSON format, containing fields for defining the action, agents involved, locations, timestamps, permissions, and expiry times. This module ensures all tasks adhere to the same structure, providing consistency in how agents interact with the blackboard.

### **2.3 Agent Interaction**
Agents (executive, planning, and robotic) interact with the blackboard server via HTTP requests. Each agent can run as an independent service, posting, reading, and updating tasks on the blackboard as needed. The executive agent posts high-level tasks, the planner breaks tasks into sub-tasks, and robots complete the assigned tasks, updating the blackboard with their statuses.

### **2.4 Concurrency Handling**
Python’s asynchronous capabilities (using asyncio) allow agents to interact with the blackboard concurrently without conflicts. This approach enables multiple agents to post, update, and read tasks simultaneously.

### **2.5 Data Persistence**
To ensure task data is persistent, SQLAlchemy and SQLite are used. This setup allows task data to be stored in a database, ensuring that tasks remain accessible across different sessions and do not get lost if the server restarts.

---

## **3. JSON Structure for Tasks**
Each task posted to the blackboard follows a structured JSON format, allowing agents to interact with the data predictably and uniformly. The format is designed to include metadata, permissions, and an expiration time for more sophisticated task management.

### **3.1 Example JSON Task Structure**
```json
{
  "id": "unique-task-id",
  "action": "move",
  "robots": ["Robot1", "Robot3"],
  "location": {"x": X, "y": Y},
  "timestamp": "global-time",
  "created_by": "executive-agent-id",
  "lineage": ["parent-task-id"],
  "permissions": {
    "owner": "rwx",
    "group": "rwx",
    "others": "rwx",
    "superuser": "rwx"
  },
  "expiry": "expiry-time"
}
```

- **id**: A unique identifier for the task.
- **action**: Specifies the type of task (e.g., "move").
- **robots**: Lists the robots assigned to the task.
- **location**: Provides coordinates for the task.
- **timestamp**: The time when the task was created.
- **created_by**: ID of the agent who created the task.
- **lineage**: Tracks parent tasks if the task has dependencies.
- **permissions**: Access control for task handling, inspired by Unix file permissions.
- **expiry**: Defines the lifespan of the task, allowing agents to disregard tasks past their expiry.

---

## **4. Task Processing Workflow**

### **4.1 Executive Agent**
The executive agent posts high-level tasks on the blackboard. For instance, it may create a task for Robot 1 to move to a specific location. The agent includes details on the task action, location, and permissions, specifying which robots are allowed to execute the task.

#### **Executive Agent Code Sample**
```python
import requests
import json

def create_task(action, robots, location, created_by, expiry):
    task = {
        "id": "unique-task-id",
        "action": action,
        "robots": robots,
        "location": location,
        "timestamp": "global-time",
        "created_by": created_by,
        "lineage": [],
        "permissions": {
            "owner": "rwx",
            "group": "rwx",
            "others": "rwx",
            "superuser": "rwx"
        },
        "expiry": expiry
    }
    requests.post('http://blackboard-server/tasks', data=json.dumps(task))
```

### **4.2 Planner Agent**
The planner agent reads tasks posted by the executive agent, splits them into sub-tasks as needed, and posts these sub-tasks back on the blackboard for robotic agents to execute.

#### **Planner Agent Code Sample**
```python
def plan_task():
    response = requests.get('http://blackboard-server/tasks')
    tasks = response.json()

    for task in tasks:
        if task['action'] == 'move' and not task['lineage']:  
            sub_tasks = create_sub_tasks(task)
            for sub_task in sub_tasks:
                requests.post('http://blackboard-server/tasks', data=json.dumps(sub_task))

def create_sub_tasks(task):
    # Example logic to split tasks
    return [task]
```

### **4.3 Robot Agents**
Each robot agent continuously monitors the blackboard for tasks assigned to it, executes the tasks, and updates the blackboard with completion status. The agent checks the permissions to ensure it has the correct access before starting a task.

#### **Robot Agent Code Sample**
```python
def execute_task(robot_id):
    response = requests.get(f'http://blackboard-server/tasks?robot={robot_id}')
    tasks = response.json()

    for task in tasks:
        if task['action'] == 'move':
            perform_move(task['location'])
            requests.put(f'http://blackboard-server/tasks/{task["id"]}', data=json.dumps({'status': 'completed'}))

def perform_move(location):
    print(f'Robot moving to {location}')
```

---

## **5. Blackboard Server Implementation with Flask and SQLAlchemy**
The blackboard server handles requests for task creation, retrieval, and updating. Here’s a basic example using Flask and SQLAlchemy for database interaction:

```python
from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blackboard.db'
db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.String, primary_key=True)
    action = db.Column(db.String, nullable=False)
    robots = db.Column(db.String, nullable=False)
    location = db.Column(db.String, nullable=False)
    timestamp = db.Column(db.String, nullable=False)
    created_by = db.Column(db.String, nullable=False)
    lineage = db.Column(db.String, nullable=True)
    permissions = db.Column(db.String, nullable=False)
    expiry = db.Column(db.String, nullable=False)

@app.route('/tasks', methods=['POST'])
def create_task():
    task_data = request.get_json()
    task = Task(**task_data)
    db.session.add(task)
    db.session.commit()
    return jsonify(task_data), 201

@app.route('/tasks', methods=['GET'])
def get_tasks():
    robot = request.args.get('robot')
    if robot:
        tasks = Task.query.filter(Task.robots.contains(robot)).all()
    else:
        tasks = Task.query.all()
    return jsonify([t.__dict__ for t in tasks])

@app.route('/tasks/<string:id>', methods=['PUT'])
def update_task(id):
    update_data = request.get_json()
    task = Task.query.get(id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    for key, value in update_data.items():
        setattr(task, key, value)
    db.session.commit()
    return jsonify(task.__dict__)

if __name__ == '__main__':
    db.create_all()
    app.run(debug=True)
```

---

## **6. Advanced Features**
- **Task Expiry Management**: The `expiry` field ensures tasks remain relevant by specifying a time limit. Tasks past their expiry are ignored.
- **Conflict Resolution**: Use atomic operations or randomized backoff to manage concurrent task claims by multiple robots.
- **Concurrency with AsyncIO**: Integrating Python’s asyncio library can enhance handling of concurrent task management.
