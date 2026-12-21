from flask import Flask, jsonify
from dotenv import load_dotenv
from . import db
from . import courses
from . import auth
import os

def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    app.json.ensure_ascii = False
    app.json.sort_keys = False

    db.init_app(app)

    app.register_blueprint(courses.bp)
    app.register_blueprint(auth.bp)

    @app.route("/")
    def index():
        return jsonify({"message": "Welcome to the MiniClass API!"})

    return app
