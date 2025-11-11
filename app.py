from flask import Flask
from routes.user import user_bp
from routes.ai_assistant import ai_bp
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app,origins=["http://localhost:3000"])
    # Register all blueprints
    app.register_blueprint(user_bp)
    app.register_blueprint(ai_bp)
    # Optionally print all routes for debug
    print(app.url_map)
    return app

if __name__ == "__main__":
    # For development/debug use
    app = create_app()
    app.run(host="0.0.0.0", port=8080, debug=True)
