from core import db
from datetime import datetime

class Communication(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    profile_id = db.Column(db.Integer)
    method = db.Column(db.String(50))  # email, phone, in-person
    subject = db.Column(db.String(255))
    message = db.Column(db.Text)
    sent_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(50))

class Template(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    subject = db.Column(db.String(255))
    body = db.Column(db.Text)

class AutoTrigger(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    trigger_event = db.Column(db.String(120))
    template_id = db.Column(db.Integer, db.ForeignKey("template.id"))
