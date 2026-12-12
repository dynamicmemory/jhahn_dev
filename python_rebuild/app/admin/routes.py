from flask import (render_template, request, redirect, url_for, session, flash, 
                   abort)
from app.admin import admin 
from app.services.auth import authenticate, logout 
from app.services.decorators import login_required
from app.services.csrf import validate_csrf_token
from app.services.projects import (get_all_projects, get_project_by_id, 
                                   create_project, update_project, delete_project)
from app.services.settings import (get_all_setting_records, get_setting_by_id,
                                   create_setting, update_setting_by_id, 
                                   delete_setting)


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


@admin.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    if request.method == "POST":
        validate_csrf_token()

        action = request.form.get("action")

        data = {
                "key": request.form.get("key", "").strip(),
                "value": request.form.get("value", ""),
                "type": request.form.get("type", "settings"), 
                "tag": request.form.get("tag", "").strip()
        }

        if not data["key"] or not data["tag"]:
            flash("Key and tag ar required.", "error")
            return redirect(url_for("admin.settings"))

        if action == "create":
            setting_id = create_setting(data)
            flash("Setting Created.", "success")
        elif action == "update":
            setting_id = request.form.get("setting_id", type=int)

            if setting_id is None or not update_setting_by_id(setting_id, data):
                flash("Setting could not be updated.", "error")
                return redirect(url_for("admin.settings"))
            
            flash("Setting updated.", "success")
        elif action == "delete":
            setting_id = request.form.get("setting_id", type=int)

            if setting_id is None or not delete_setting(setting_id):
                flash("Setting could not be deleted.", "error")
                return redirect(url_for("admin.settings"))
            
            flash("Setting deleted.", "success")
            return redirect(url_for("admin.settings"))
        else:
            flash("Invalid action.", "error")
            return redirect(url_for("admin.settings"))

    records = get_all_setting_records()
    selected_id = request.args.get("id", type=int)
    selected_setting = get_setting_by_id(selected_id) if selected_id else None

    return render_template("admin/settings.html", 
                           records=records,
                           selected_setting=selected_setting)
