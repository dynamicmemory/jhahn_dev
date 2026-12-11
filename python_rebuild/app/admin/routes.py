from flask import (render_template, request, redirect, url_for, session, flash, 
                   abort)
from app.admin import admin 
from app.services.auth import authenticate, logout 
from app.services.decorators import login_required
from app.services.csrf import validate_csrf_token
from app.services.projects import (get_all_projects, get_project_by_id, 
                                   create_project, update_project, delete_project)


@admin.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        validate_csrf_token()

        username: str = request.form.get("username", "").strip()
        password: str = request.form.get("password", "")

        if authenticate(username, password):
            return redirect(url_for("admin.dashboard"))

        flash("Invalid username or password.", "error")

    return render_template("admin/login.html")


@admin.route("/logout")
def logout_route():
    logout() 
    return redirect(url_for("admin.login"))


@admin.route("/")
@login_required
def dashboard():
    return render_template("admin/dashboard.html")


@admin.route("/projects")
@login_required
def projects():
    projects = get_all_projects()

    return render_template("admin/projects.html", projects=projects)


@admin.route("/projects/create", methods=["GET", "POST"])
@login_required
def create_project_route():
    """Project creation page in backend cms"""
    if request.method == "POST":
        validate_csrf_token()

        create_project({
            "name": request.form["name"].strip(),
            "slug": request.form["slug"].strip(),
            "section": request.form["section"].strip(),
            "rank": request.form["rank"].strip(),
            "languages": request.form["languages"].strip(),
            "description": request.form["description"].strip(),
            "content": request.form["content"],
            "publish": 1 if request.form.get("publish") else 0
        })

        flash("Project created.", "success")
        return redirect(url_for("admin.projects"))

    return render_template("admin/project_form.html", project=None)


@admin.route("/projects/<int:project_id>/edit", methods=["GET", "POST"])
@login_required
def edit_project_route(project_id: int):
    project = get_project_by_id(project_id)

    if project is None:
        abort(404)

    if request.method == "POST":
        validate_csrf_token()

        update_project(project_id, {
            "name": request.form["name"].strip(),
            "slug": request.form["slug"].strip(),
            "section": request.form["section"].strip(),
            "rank": request.form["rank"].strip(),
            "languages": request.form["languages"].strip(),
            "description": request.form["description"].strip(),
            "content": request.form["content"],
            "publish": 1 if request.form.get("publish") else 0
        })

        flash("Project updated.", "success")
        return redirect(url_for("admin.projects"))

    return render_template("admin/project_form.html", project=project)


@admin.route("/projects/<int:project_id>/delete", methods=["POST"])
@login_required
def delete_project_route(project_id: int):
    validate_csrf_token()

    delete_project(project_id)

    flash("Project deleted.", "success")
    return redirect(url_for("admin.projects"))

