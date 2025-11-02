from core import db
from datetime import datetime

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    status = db.Column(db.String(50))

class TaskGroup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"))
    name = db.Column(db.String(120))

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    group_id = db.Column(db.Integer, db.ForeignKey("task_group.id"))
    title = db.Column(db.String(120))
    details = db.Column(db.Text)
    assigned_to = db.Column(db.Integer)
    start_date = db.Column(db.Date)
    due_date = db.Column(db.Date)
    status = db.Column(db.String(50))
