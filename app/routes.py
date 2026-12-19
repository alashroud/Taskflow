from datetime import datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .models import PRIORITIES, STATUSES
from .repositories.task_repository import TaskRepository

bp = Blueprint("tasks", __name__)
repo = TaskRepository()


def _read_form():
    """Validate and clean form input. Returns (data, error)."""
    title = request.form.get("title", "").strip()
    if not title:
        return None, "Title is required."
    due_raw = request.form.get("due_date", "").strip()
    due_date = datetime.strptime(due_raw, "%Y-%m-%d").date() if due_raw else None
    return {
        "title": title,
        "description": request.form.get("description", "").strip(),
        "assignee": request.form.get("assignee", "").strip(),
        "status": request.form.get("status", "To Do"),
        "priority": request.form.get("priority", "Medium"),
        "due_date": due_date,
    }, None


# READ (list)
@bp.route("/")
def index():
    status = request.args.get("status", "")
    search = request.args.get("q", "").strip()
    tasks = repo.get_all(status=status or None, search=search or None)
    return render_template(
        "index.html", tasks=tasks, counts=repo.count_by_status(),
        statuses=STATUSES, current_status=status, search=search,
    )


# CREATE
@bp.route("/tasks/new", methods=["GET", "POST"])
def create_task():
    if request.method == "POST":
        data, error = _read_form()
        if error:
            flash(error, "error")
            return render_template("form.html", task=None, form=request.form,
                                   statuses=STATUSES, priorities=PRIORITIES)
        repo.add(**data)
        flash("Task created.", "success")
        return redirect(url_for("tasks.index"))
    return render_template("form.html", task=None, form={},
                           statuses=STATUSES, priorities=PRIORITIES)


# READ (single)
@bp.route("/tasks/<int:task_id>")
def view_task(task_id):
    task = repo.get_by_id(task_id) or abort(404)
    return render_template("detail.html", task=task)


# UPDATE
@bp.route("/tasks/<int:task_id>/edit", methods=["GET", "POST"])
def edit_task(task_id):
    task = repo.get_by_id(task_id) or abort(404)
    if request.method == "POST":
        data, error = _read_form()
        if error:
            flash(error, "error")
            return render_template("form.html", task=task, form=request.form,
                                   statuses=STATUSES, priorities=PRIORITIES)
        repo.update(task, **data)
        flash("Task updated.", "success")
        return redirect(url_for("tasks.index"))
    return render_template("form.html", task=task, form={},
                           statuses=STATUSES, priorities=PRIORITIES)


# DELETE
@bp.route("/tasks/<int:task_id>/delete", methods=["POST"])
def delete_task(task_id):
    task = repo.get_by_id(task_id) or abort(404)
    repo.delete(task)
    flash("Task deleted.", "success")
    return redirect(url_for("tasks.index"))
