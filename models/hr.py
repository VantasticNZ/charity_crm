from core import db
from datetime import datetime

class TrainingCourse(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    description = db.Column(db.Text)
    expiry_years = db.Column(db.Integer)

class TrainingRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    profile_id = db.Column(db.Integer)
    course_id = db.Column(db.Integer, db.ForeignKey("training_course.id"))
    completion_date = db.Column(db.Date)
    expiry_date = db.Column(db.Date)

class Hazard(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.Text)
    location = db.Column(db.String(255))
    risk_rating = db.Column(db.String(50))
    review_date = db.Column(db.Date)

class Incident(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date)
    location = db.Column(db.String(255))
    description = db.Column(db.Text)
    corrective_action = db.Column(db.Text)
    status = db.Column(db.String(50))
