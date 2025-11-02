# models/people.py
from core import db
from datetime import datetime

# -------------------------------------------------------------------
# Main Profile Model
# -------------------------------------------------------------------
class Profile(db.Model):
    __tablename__ = "profiles"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    profile_type = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120))
    phone = db.Column(db.String(50))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    roles = db.relationship("ProfileRole", backref="profile", cascade="all, delete-orphan")
    relationships_from = db.relationship(
        "Relationship",
        foreign_keys="Relationship.person_id",
        backref="person",
        cascade="all, delete-orphan"
    )
    relationships_to = db.relationship(
        "Relationship",
        foreign_keys="Relationship.related_to_id",
        backref="related_to",
        cascade="all, delete-orphan"
    )

    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

# -------------------------------------------------------------------
# Profile Roles (Donor, Volunteer, etc.)
# -------------------------------------------------------------------
class ProfileRole(db.Model):
    __tablename__ = "profile_roles"

    id = db.Column(db.Integer, primary_key=True)
    profile_id = db.Column(db.Integer, db.ForeignKey("profiles.id"))
    role_type = db.Column(db.String(50), nullable=False)
    active_from = db.Column(db.Date)
    active_to = db.Column(db.Date)

# -------------------------------------------------------------------
# Relationships Between Profiles
# -------------------------------------------------------------------
class Relationship(db.Model):
    __tablename__ = "relationships"

    id = db.Column(db.Integer, primary_key=True)
    person_id = db.Column(db.Integer, db.ForeignKey("profiles.id"))
    related_to_id = db.Column(db.Integer, db.ForeignKey("profiles.id"))
    relationship_type = db.Column(db.String(50), nullable=False)
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
