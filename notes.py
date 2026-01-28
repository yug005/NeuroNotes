from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import Note
from database import db
from ai import summarize_text

notes_bp = Blueprint("notes", __name__, url_prefix="/notes")


@notes_bp.route("/", methods=["POST"])
@jwt_required()
def create_note():
    # JWT identity is stored as a string; convert to int for DB use
    user_id = int(get_jwt_identity())
    data = request.get_json()

    if not data or "content" not in data:
        return jsonify(msg="content required"), 400

    note = Note(content=data["content"], user_id=user_id)
    db.session.add(note)
    db.session.commit()

    return jsonify(id=note.id), 201


@notes_bp.route("/<int:note_id>/generate-tasks", methods=["POST"])
@jwt_required()
def generate_tasks_from_note(note_id):
    user_id = int(get_jwt_identity())
    note = Note.query.filter_by(id=note_id, user_id=user_id).first()
    if not note:
        return jsonify(msg="note not found"), 404

    # Simple heuristic: extract lines starting with - or * as tasks
    lines = note.content.split('\n')
    tasks = [line.strip('- *').strip() for line in lines if line.strip().startswith(('- ', '* ')) and line.strip()]

    # Create tasks in DB
    created = []
    for title in tasks[:5]:  # limit to 5
        if title:
            task = Task(title=title, user_id=user_id)
            db.session.add(task)
            created.append({"id": task.id, "title": title})

    db.session.commit()
    return jsonify(generated_tasks=created), 201


@notes_bp.route("/", methods=["GET"])
@jwt_required()
def list_notes():
    # list all notes for the logged-in user
    user_id = int(get_jwt_identity())
    notes = Note.query.filter_by(user_id=user_id).all()
    result = [{"id": n.id, "content": n.content} for n in notes]
    return jsonify(notes=result)
