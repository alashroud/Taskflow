from datetime import date

from . import db

STATUSES = ["To Do", "In Progress", "Done"]
PRIORITIES = ["Low", "Medium", "High"]


class Task(db.Model):
    """Model layer (MVC): describes the data stored in the database."""

    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, default="")
    assignee = db.Column(db.String(80), default="")
    status = db.Column(db.String(20), nullable=False, default="To Do")
    priority = db.Column(db.String(10), nullable=False, default="Medium")
    due_date = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    @property
    def is_overdue(self):
        return bool(self.due_date and self.status != "Done" and self.due_date < date.today())
