from flask import Blueprint, render_template 
from app.database import get_db
from datetime import datetime

main = Blueprint("main", __name__)


@main.route("/")
def index():
    db = get_db()

    projects = db.execute("""
        SELECT name, slug, section, rank, languages, description 
        FROM projects 
        WHERE publish = 1 
        ORDER BY rank ASC
        """).fetchall()

    settings = db.execute("SELECT key, value FROM settings").fetchall()
    settings = {row["key"]: row["value"] for row in settings}

    return render_template(
            "index.html",
            projects=projects,
            settings=settings,
            current_year=datetime.now().year
    )

    

