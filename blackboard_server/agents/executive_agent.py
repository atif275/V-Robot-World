import requests
import json
import uuid
from datetime import datetime, timedelta

def create_task(action, robots, location, created_by, expiry):
    task = {
        "id": str(uuid.uuid4()),
        "action": action,
        "robots": robots,
        "location": location,
        "timestamp": datetime.utcnow().isoformat(),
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
    response = requests.post('http://localhost:5000/tasks', headers={"Content-Type": "application/json"}, data=json.dumps(task))
    print("Task creation response:", response.status_code, response.text)

if __name__ == "__main__":
    expiry_time = (datetime.utcnow() + timedelta(hours=1)).isoformat()
    create_task(action="move", robots=["robot1"], location={"x": 0.5, "y": 0.5}, created_by="executive_agent", expiry=expiry_time)
