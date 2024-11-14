import requests
import json
import uuid

def plan_task():
    response = requests.get('http://localhost:5000/tasks')
    if response.ok:
        tasks = response.json()
        for task in tasks:
            if task['action'] == 'move' and not task['lineage']:
                sub_tasks = create_sub_tasks(task)
                for sub_task in sub_tasks:
                    requests.post('http://localhost:5000/tasks', headers={"Content-Type": "application/json"}, data=json.dumps(sub_task))
                print("Subtasks created successfully.")

def create_sub_tasks(task):
    sub_task1 = {
        **task,
        "id": str(uuid.uuid4()),
        "location": {"x": task["location"]["x"] + 0.1, "y": task["location"]["y"]},
        "lineage": [task["id"]],
    }
    sub_task2 = {
        **task,
        "id": str(uuid.uuid4()),
        "location": {"x": task["location"]["x"], "y": task["location"]["y"] + 0.1},
        "lineage": [task["id"]],
    }
    return [sub_task1, sub_task2]

if __name__ == "__main__":
    plan_task()
