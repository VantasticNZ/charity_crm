# people/routes.py
from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy import or_
from datetime import datetime
from core import db
from models.people import Profile, ProfileRole, Relationship

people_bp = Blueprint(
    "people_bp",
    __name__,
    url_prefix="/people",
    template_folder="templates"
)

PROFILE_TYPES = ["Individual", "Entity"]
ROLE_TYPES = ["Donor", "Volunteer", "Fundraiser", "Staff", "Supplier"]
REL_TYPES = ["Partner", "Manager", "Child", "Employer", "Employee", "Colleague"]

# -------------------------------------------------------------------
# List all people
# -------------------------------------------------------------------
@people_bp.route("/")
def list_people():
    profiles = Profile.query.order_by(Profile.last_name.asc()).all()
    return render_template("people_list.html", profiles=profiles)

# -------------------------------------------------------------------
# Add a new person
# -------------------------------------------------------------------
@people_bp.route("/add", methods=["GET", "POST"])
def add_person():
    if request.method == "POST":
        first_name = request.form["first_name"].strip()
        last_name = request.form["last_name"].strip()
        profile_type = request.form["profile_type"]
        email = request.form.get("email")
        phone = request.form.get("phone")
        notes = request.form.get("notes")

        # Duplicate check
        similar = Profile.query.filter(
            or_(
                Profile.first_name.ilike(f"%{first_name}%"),
                Profile.last_name.ilike(f"%{last_name}%"),
                Profile.email.ilike(f"%{email}%") if email else False
            )
        ).all()

        if similar:
            flash("Possible duplicate(s) found. Please check before adding:", "warning")
            return render_template(
                "people_add.html",
                similar=similar,
                profile_types=PROFILE_TYPES
            )

        profile = Profile(
            first_name=first_name,
            last_name=last_name,
            profile_type=profile_type,
            email=email,
            phone=phone,
            notes=notes
        )
        db.session.add(profile)
        db.session.commit()
        flash("Profile added successfully!", "success")
        return redirect(url_for("people_bp.list_people"))

    return render_template("people_add.html", profile_types=PROFILE_TYPES)

# -------------------------------------------------------------------
# Add a Role to a Person
# -------------------------------------------------------------------
@people_bp.route("/<int:profile_id>/add_role", methods=["GET", "POST"])
def add_role(profile_id):
    profile = Profile.query.get_or_404(profile_id)

    if request.method == "POST":
        role_type = request.form["role_type"]
        active_from = request.form.get("active_from")
        active_to = request.form.get("active_to")

        new_role = ProfileRole(
            profile_id=profile.id,
            role_type=role_type,
            active_from=datetime.strptime(active_from, "%Y-%m-%d") if active_from else None,
            active_to=datetime.strptime(active_to, "%Y-%m-%d") if active_to else None
        )
        db.session.add(new_role)
        db.session.commit()
        flash(f"Added role '{role_type}' to {profile.full_name()}", "success")
        return redirect(url_for("people_bp.view_person", profile_id=profile.id))

    return render_template("add_role.html", profile=profile, role_types=ROLE_TYPES)

# -------------------------------------------------------------------
# Add Relationship Between Profiles
# -------------------------------------------------------------------
@people_bp.route("/<int:profile_id>/add_relationship", methods=["GET", "POST"])
def add_relationship(profile_id):
    person = Profile.query.get_or_404(profile_id)
    others = Profile.query.filter(Profile.id != person.id).all()

    if request.method == "POST":
        related_id = request.form["related_to"]
        rel_type = request.form["relationship_type"]

        rel = Relationship(
            person_id=person.id,
            related_to_id=related_id,
            relationship_type=rel_type
        )
        db.session.add(rel)
        db.session.commit()
        flash(f"Added relationship '{rel_type}' for {person.full_name()}", "success")
        return redirect(url_for("people_bp.view_person", profile_id=person.id))

    return render_template("add_relationship.html", person=person, others=others, rel_types=REL_TYPES)

# -------------------------------------------------------------------
# View a single profile (with roles and relationships)
# -------------------------------------------------------------------
@people_bp.route("/<int:profile_id>")
def view_person(profile_id):
    profile = Profile.query.get_or_404(profile_id)
    return render_template("person_view.html", profile=profile)
