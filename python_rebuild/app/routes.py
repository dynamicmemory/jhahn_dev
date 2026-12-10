from datetime import datetime
from flask import Blueprint, render_template, request, abort

from app.database import get_db
from app.services.markdown import render_markdown
from app.services.projects import get_published_projects, get_project_by_slug, format_last_updated
from app.services.settings import get_all_settings

main = Blueprint("main", __name__)


@main.route("/")
def index():
    db = get_db()
    projects: list = get_published_projects()
    settings: dict = get_all_settings()

    slug = request.args.get("project")
    project = None 
    content = None 

    if slug: 
        project = get_project_by_slug(slug)

        if project is not None:
            md: str = project["content"]
            last_updated: str = format_last_updated(project["last_updated"])
            md = md.replace("{{last_updated}}", last_updated)
            content = render_markdown(md)
        else:
            abort(404)

    return render_template(
        "index.html",
        projects=projects,
        settings=settings,
        project=project,
        content=content,
        current_year=datetime.now().year
    )

    

