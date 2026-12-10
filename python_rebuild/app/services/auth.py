from werkzeug.security import generate_password_hash, check_password_hash
from flask import session 
from app.database import get_db 


def authenticate(username: str, password: str) -> bool:
    """ Authenticates a user on login """
    db = get_db() 

    user: dict = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
           ).fetchone()
    
    if user is None:
        return False 

    if not check_password_hash(user["password"], password):
        return False 

    session.clear()
    session["user_id"] = user["id"]
    session["username"] = user["username"]

    return True


def logout():
    session.clear()


#TODO Currently creates admins only, no need for other roles yet
def create_user(username, password) -> bool:
    """ Create a new user """
    db = get_db()

    password_hash: str = generate_password_hash(password) 
    db.execute("""
        INSERT INTO users (username, password, role)
        VALUES (?, ?, 'admin')
        """, (username, password_hash)
    )

    #TODO: Needs a failure path.
    db.commit()
    return True
