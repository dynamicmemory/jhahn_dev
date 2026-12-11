from getpass import getpass
from app import create_app
from app.database import get_db
from werkzeug.security import check_password_hash

app = create_app()

with app.app_context():
    username = input("Username: ").strip()
    password = getpass("Password: ")

    user = get_db().execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    ).fetchone()

    if user is None:
        print("User does not exist.")
    else:
        print("User exists.")
        print("Role:", user["role"])
        print("Password hash valid:", check_password_hash(
            user["password"], password
        ))
