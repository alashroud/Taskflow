from .. import db
from ..models import Task


class TaskRepository:
    """Repository Pattern: the ONLY place that talks to the database.

    Routes (controllers) call these methods and never write queries themselves,
    so the storage engine (SQLite/PostgreSQL) can change without touching them.
    """

    # ---- Read ----
    def get_all(self, status=None, search=None):
        query = Task.query
        if status:
            query = query.filter(Task.status == status)
        if search:
            query = query.filter(Task.title.ilike(f"%{search}%"))
        return query.order_by(Task.id.desc()).all()

    def get_by_id(self, task_id):
        return db.session.get(Task, task_id)

    def count_by_status(self):
        return {
            status: Task.query.filter_by(status=status).count()
            for status in ("To Do", "In Progress", "Done")
        }

    # ---- Create ----
    def add(self, **data):
        task = Task(**data)
        db.session.add(task)
        db.session.commit()
        return task

    # ---- Update ----
    def update(self, task, **data):
        for key, value in data.items():
            setattr(task, key, value)
        db.session.commit()
        return task

    # ---- Delete ----
    def delete(self, task):
        db.session.delete(task)
        db.session.commit()
