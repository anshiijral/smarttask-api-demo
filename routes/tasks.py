from flask import Blueprint, request
from services.task_service import TaskService
from utils.validators import validate_task_payload

tasks_bp = Blueprint("tasks", __name__)
task_service = TaskService()

@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    """
    Returns all tasks currently stored in memory.
    Optional query parameter:
    - status: filter tasks by pending/completed
    """
    status = request.args.get("status")
    tasks = task_service.get_all_tasks(status=status)
    return {"tasks": tasks}, 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """
    Returns a single task by its unique ID.
    """
    task = task_service.get_task_by_id(task_id)

    if not task:
        return {"error": "Task not found"}, 404

    return {"task": task}, 200

@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    """
    Creates a new task.
    Required JSON body:
    {
        "title": "Prepare demo",
        "description": "Prepare hackathon project demo",
        "priority": "high"
    }
    """
    data = request.get_json() or {}
    errors = validate_task_payload(data)

    if errors:
        return {"errors": errors}, 400

    task = task_service.create_task(data)
    return {"message": "Task created successfully", "task": task}, 201

@tasks_bp.route("/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    """
    Marks a task as completed.
    """
    task = task_service.mark_task_completed(task_id)

    if not task:
        return {"error": "Task not found"}, 404

    return {"message": "Task marked as completed", "task": task}, 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """
    Deletes a task by its ID.
    """
    deleted = task_service.delete_task(task_id)

    if not deleted:
        return {"error": "Task not found"}, 404

    return {"message": "Task deleted successfully"}, 200
