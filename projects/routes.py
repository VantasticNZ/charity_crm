# projects/routes.py
from flask import Blueprint, render_template, request, redirect, url_for
from core import db
from models.projects import Project, TaskGroup, Task

projects_bp = Blueprint(
    "projects_bp",
    __name__,
    url_prefix="/projects",
    template_folder="templates"
)

@projects_bp.route("/")
def list_projects():
    projects = Project.query.all()
    return render_template("projects_list.html", projects=projects)

@projects_bp.route("/add", methods=["GET", "POST"])
def add_project():
    if request.method == "POST":
        project = Project(
            name=request.form["name"],
            description=request.form.get("description"),
            start_date=request.form.get("start_date"),
            end_date=request.form.get("end_date"),
            status=request.form.get("status")
        )
        db.session.add(project)
        db.session.commit()
        return redirect(url_for("projects_bp.list_projects"))
    return render_template("projects_add.html")
