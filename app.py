from flask import Flask
from routes.tasks import tasks_bp
from routes.health import health_bp
from config import Config

def create_app():
    """
    Creates and configures the Flask application.
    Registers API blueprints and loads app configuration.
    """
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(health_bp)
    app.register_blueprint(tasks_bp, url_prefix="/api")

    return app

if __name__ == "__main__":
    application = create_app()
    application.run(host="0.0.0.0", port=5000, debug=True)
