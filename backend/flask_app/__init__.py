from flask import Flask, render_template
from dotenv import load_dotenv
from flask_wtf.csrf import CSRFProtect
from backend.flask_app import students
from . import db
from . import courses
from . import auth
from . import blog
import os

def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    CSRFProtect(app)

    app.json.ensure_ascii = False
    app.json.sort_keys = False

    db.init_app(app)
    app.register_blueprint(students.bp)
    app.register_blueprint(courses.bp)
    app.register_blueprint(auth.bp)
    app.register_blueprint(blog.bp)

    @app.route("/")
    def home():
        conn = db.get_db()
        with conn.cursor() as cur:
            cur.execute("""
                SELECT
                (SELECT COUNT(*) FROM students) AS total_students,
                (SELECT COUNT(*) FROM courses) AS total_courses,
                (SELECT COUNT(*) FROM enrollments) AS total_enrollments,
                (SELECT COUNT(*) FROM posts) AS total_posts;
            """)

            stats = cur.fetchone()
        return render_template("home.html", stats=stats)
    return app
