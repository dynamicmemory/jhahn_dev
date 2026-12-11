from getpass import getpass 
from app import create_app 
from app.services.auth import create_user 

app = create_app() 

with app.app_context():
    username = input("Username: ").strip()
    password = getpass("Password: ")
    confirm = getpass("Confirm password: ")

    if password != confirm:
        raise SystemExit("Passwords do not match.")

    create_user(username, password)

    print("Admin account created.")
