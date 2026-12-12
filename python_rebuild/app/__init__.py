import os
from flask import Flask, render_template, request, session
from app.services.csrf import generate_csrf_token 
from app.services.settings import get_all_settings


def create_app():
    """ Entry point function for the site """
    app = Flask(__name__, static_folder="../static")

    app.config["SECRET_KEY"] = "development_only_change_me"
    
    app.config["DATABASE"] = os.path.join(app.instance_path, "portfolio.db")
    os.makedirs(app.instance_path, exist_ok=True)

    from app.database import close_db
    app.teardown_appcontext(close_db)

    from app.routes import main 
    from app.admin import admin
    app.register_blueprint(main)
    app.register_blueprint(admin)

    @app.context_processor 
    def inject_csrf_token():
        return {"csrf_token": generate_csrf_token}

    
    @app.before_request
    def check_maintenance_mode():
        # Admin routes and stsic files must remain accessible 
        if request.blueprint == "admin" or request.endpoint == "static":
            return 

        # Logged in user can access as normal
        if session.get("user_id"):
            return 

        settings = get_all_settings()
        maintenance = settings.get("maintenance_mode", "").strip().lower()

        if maintenance == '1':
            return render_template("maintenance.html"), 503
        
    return app



