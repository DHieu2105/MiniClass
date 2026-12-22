from flask import Blueprint, jsonify, g, render_template
from .auth import login_required, admin_required
from . import db

bp = Blueprint("students", __name__, url_prefix="/students")

@bp.route("")
@admin_required
def get_students():
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT s.student_code, s.full_name, s.gpa, u.email
            FROM students s
            JOIN users u ON s.user_id = u.id
            ORDER BY s.full_name ASC
        """)
        students = cur.fetchall()

    return jsonify(students)

@bp.route("/<student_code>/profile")
@login_required
def get_student_profile(student_code):
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT
                s.user_id,
                s.student_code,
                s.full_name,
                s.date_of_birth,
                s.phone,
                s.gpa,
                u.email
            FROM students s
            JOIN users u ON s.user_id = u.id
            WHERE s.student_code = %s
        """, (student_code,))

        student = cur.fetchone()

    if student is None:
        return jsonify({
            "message": "Student not found"
        }), 404

    if g.user["role"] != "admin" and g.user["id"] != student["user_id"]:
        return jsonify({
            "message": "Access denied"
        }), 403

    return jsonify(student)

@bp.route("/<student_code>/tuition")
@login_required
def get_student_tuition(student_code):
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT s.user_id, s.student_code, s.full_name,
                   COUNT(c.id) AS tong_mon_hoc,
                   COALESCE(SUM(c.credits), 0) AS tong_tin_chi,
                   COALESCE(SUM(c.tuition), 0) AS tong_hoc_phi
            FROM students s
            LEFT JOIN enrollments e ON s.id = e.student_id
            LEFT JOIN courses c ON e.course_id = c.id
            WHERE s.student_code = %s
            GROUP BY s.user_id, s.student_code, s.full_name
        """, (student_code,))
        tuition = cur.fetchone()

    if tuition is None:
        return jsonify({"message": "Student not found"}), 404

    owner_id = tuition.pop("user_id")
    if g.user["role"] != "admin" and g.user["id"] != owner_id:
        return jsonify({"message": "Access denied"}), 403

    return jsonify(tuition)

@bp.route("/view")
@admin_required
def student_page():
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT
                s.student_code,
                s.full_name,
                s.gpa,
                u.email
            FROM students s
            JOIN users u ON s.user_id = u.id
            ORDER BY s.id
        """)

        students = cur.fetchall()

    return render_template(
        "students/index.html",
        students=students
    )
