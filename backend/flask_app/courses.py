from flask import Blueprint, jsonify, g, render_template
from .auth import login_required, admin_required
from . import db

bp = Blueprint("courses", __name__, url_prefix="/courses")


@bp.route("")
def get_courses():
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT course_code, course_name, credits, tuition
            FROM courses
            ORDER BY tuition DESC NULLS LAST
        """)
        courses = cur.fetchall()

    return jsonify(courses)


@bp.route("/<course_code>")
def get_course(course_code):
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT course_code, course_name, credits
            FROM courses
            WHERE course_code = %s
        """, (course_code,))

        course = cur.fetchone()

    if course is None:
        return jsonify({"message": "Course not found"}), 404

    return jsonify(course)

@bp.route("/view")
@admin_required
def course_page():
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT course_code, course_name, credits, tuition
            FROM courses
            ORDER BY tuition DESC NULLS LAST
        """)
        courses = cur.fetchall()

    return render_template("courses/index.html", courses=courses)