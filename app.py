from flask import Flask, jsonify, send_from_directory
from flask_jwt_extended import JWTManager
from database import db
def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///neuronotes.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = "change-this-secret"

    db.init_app(app)
    JWTManager(app)

    # import and register blueprints after app creation to avoid circular imports
    from auth import auth_bp
    from notes import notes_bp
    from tasks import tasks_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(notes_bp)
    app.register_blueprint(tasks_bp)

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify(status="ok")

    @app.route("/")
    def index():
        return send_from_directory("static", "index.html")

    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
