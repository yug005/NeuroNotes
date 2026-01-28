from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Task
from database import db

tasks_bp = Blueprint("tasks", __name__, url_prefix="/tasks")


@tasks_bp.route("/", methods=["POST"])
@jwt_required()
def create_task():
    user_id = int(get_jwt_identity())
    data = request.get_json()

    if not data or "title" not in data:
        return jsonify(msg="title required"), 400

    task = Task(title=data["title"], user_id=user_id)
    db.session.add(task)
    db.session.commit()

    return jsonify(id=task.id), 201


@tasks_bp.route("/", methods=["GET"])
@jwt_required()
def list_tasks():
    user_id = int(get_jwt_identity())
    tasks = Task.query.filter_by(user_id=user_id).all()

    return jsonify([
        {"id": t.id, "title": t.title, "completed": t.completed}
        for t in tasks
    ])


@tasks_bp.route("/<int:task_id>", methods=["PATCH"])
@jwt_required()
def patch_task(task_id):
    user_id = int(get_jwt_identity())
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not task:
        return jsonify(msg="task not found"), 404

    data = request.get_json() or {}
    if "completed" in data:
        task.completed = bool(data.get("completed"))
    else:
        task.completed = True

    db.session.commit()
    return jsonify(task={"id": task.id, "title": task.title, "completed": bool(task.completed)})
