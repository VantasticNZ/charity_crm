# app.py
import sys, os
sys.path.append(os.path.dirname(__file__))  # ensure current folder is importable

from core import create_app, db
from people.routes import people_bp
from projects.routes import projects_bp

# -------------------------------------------------------------------
# Create the Flask app (switch live=True for production deployment)
# -------------------------------------------------------------------
app = create_app(live=False)

# -------------------------------------------------------------------
# Register Blueprints
# -------------------------------------------------------------------
app.register_blueprint(people_bp)
app.register_blueprint(projects_bp)

# -------------------------------------------------------------------
# Create all tables on the first request (Flask 3+ compatible)
# -------------------------------------------------------------------
@app.before_request
def create_tables_once():
    """Create all database tables once when the app starts."""
    if not getattr(app, "_tables_created", False):
        with app.app_context():
            db.create_all()
            app._tables_created = True

# -------------------------------------------------------------------
# Routes
# -------------------------------------------------------------------
@app.route("/")
def index():
    return """
    <h1>Welcome to Charity CRM</h1>
    <p>A modular, efficient and scalable relationship management system.</p>
    <ul>
        <li><a href="/people/">People & Entities</a></li>
        <li><a href="/projects/">Projects & Campaigns</a></li>
    </ul>
    """

@app.route("/dashboard")
def dashboard():
    return "<h1>Dashboard Coming Soon!</h1>"

# -------------------------------------------------------------------
# Entry Point
# -------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=app.config.get("DEBUG", True))
