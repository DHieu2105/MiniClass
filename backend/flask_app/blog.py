from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, g, abort
)

from . import db
from .auth import login_required

bp = Blueprint("blog", __name__, url_prefix="/blog")

@bp.route("/")
def index():
    keyword = request.args.get("keyword", "").strip()
    escaped_keyword = keyword.replace("!", "!!").replace("%", "!%").replace("_", "!_")
    pattern = f"%{escaped_keyword}%"
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT
                p.id,
                p.title,
                p.content,
                p.created_at,
                p.author_id,
                u.username
            FROM posts p
            LEFT JOIN users u ON p.author_id = u.id
            WHERE %s
               OR p.title ILIKE %s ESCAPE '!'
               OR p.content ILIKE %s ESCAPE '!'
            ORDER BY p.created_at DESC, p.id DESC
        """, (not keyword, pattern, pattern))

        posts = cur.fetchall()

    return render_template("blog/index.html", posts=posts, keyword=keyword)

@bp.route("/create", methods=["GET", "POST"])
@login_required
def create():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Vui lòng nhập đầy đủ nội dung", "error")

        elif len(title) > 255:
            flash("Tiêu đề tối đa 255 ký tự", "error")

        else:
            conn = db.get_db()

            with conn.cursor() as cur:
                cur.execute("""
                    INSERT INTO posts (author_id, title, content)
                    VALUES (%s, %s, %s)
                """, (g.user["id"], title, content))

            conn.commit()

            flash("Đăng bài thành công", "success")

            return redirect(url_for("blog.index"))

    return render_template("blog/form.html", post=None)

def get_post(post_id):
    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, author_id, title, content
            FROM posts
            WHERE id = %s
        """, (post_id,))

        post = cur.fetchone()

    if post is None:
        abort(404)

    if g.user["role"] != "admin" and post["author_id"] != g.user["id"]:
        abort(403)

    return post


@bp.route("/<int:post_id>/update", methods=["GET", "POST"])
@login_required
def update(post_id):

    post = get_post(post_id)

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            flash("Vui lòng nhập đầy đủ nội dung", "error")

        elif len(title) > 255:
            flash("Tiêu đề tối đa 255 ký tự", "error")

        else:
            conn = db.get_db()

            with conn.cursor() as cur:
                cur.execute("""
                    UPDATE posts
                    SET title = %s, content = %s
                    WHERE id = %s AND (author_id = %s OR %s)
                """, (title, content, post_id, g.user["id"], g.user["role"] == "admin"))
                if cur.rowcount == 0:
                    abort(404)

            conn.commit()

            flash("Cập nhật thành công", "success")

            return redirect(url_for("blog.index"))

    return render_template("blog/form.html", post=post)


@bp.route("/<int:post_id>/delete", methods=["POST"])
@login_required
def delete(post_id):

    get_post(post_id)

    conn = db.get_db()

    with conn.cursor() as cur:
        cur.execute("""
            DELETE FROM posts
            WHERE id = %s AND (author_id = %s OR %s)
        """, (post_id, g.user["id"], g.user["role"] == "admin"))
        if cur.rowcount == 0:
            abort(404)

    conn.commit()

    flash("Đã xóa bài viết", "success")

    return redirect(url_for("blog.index"))
