from core import db
from datetime import datetime

class Asset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    location = db.Column(db.String(255))
    value = db.Column(db.Float)
    supplier = db.Column(db.String(120))
    life_years = db.Column(db.Integer)

class Consumable(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    quantity = db.Column(db.Integer)
    value = db.Column(db.Float)
    type = db.Column(db.String(120))

class Room(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120))
    location = db.Column(db.String(255))
    type = db.Column(db.String(120))
    size = db.Column(db.String(50))
    sponsor = db.Column(db.String(120))
    sponsor_value = db.Column(db.Float)
    sponsor_until = db.Column(db.Date)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, db.ForeignKey("room.id"))
    guest_name = db.Column(db.String(120))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
