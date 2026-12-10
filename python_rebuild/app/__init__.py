import os
from flask import Flask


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

    return app
