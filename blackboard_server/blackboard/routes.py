from flask import Blueprint, request, jsonify, render_template
# from blackboard import db
# from blackboard.models import Task
from .models import Task  # Assuming Task is defined in models.py
from . import db  # Import the existing db instance



# Define a Blueprint for routes
blueprint = Blueprint('routes', __name__)

@blueprint.route('/', methods=['GET'])
def home():
    return render_template('index.html')  # This will render index.html



@blueprint.route('/tasks', methods=['POST'])
def create_task():
    task_data = request.get_json()
    task = Task(**task_data)
    db.session.add(task)
    db.session.commit()
    return jsonify(task_data), 201


@blueprint.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks])



@blueprint.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    with current_app.app_context():
        task = Task.query.get(task_id)
        if task is None:
            return jsonify({"error": "Task not found"}), 404
        
        # Check task status or timestamp before updating
        if task.status == 'completed':  # Skip if already completed
            return jsonify({"message": "Task already completed"}), 200
        
        data = request.get_json()
        
        # Begin transaction
        try:
            task.status = data.get("status", task.status)
            db.session.commit()  # Commit transaction
            return jsonify(task.to_dict())
        except Exception as e:
            db.session.rollback()  # Rollback in case of error
            return jsonify({"error": str(e)}), 500


@blueprint.route('/tasks/<string:id>', methods=['DELETE'])
def delete_task(id):
    task = Task.query.get(id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    db.session.delete(task)
    db.session.commit()
    return '', 204