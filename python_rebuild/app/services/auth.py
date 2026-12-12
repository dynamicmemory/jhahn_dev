import time 

from werkzeug.security import generate_password_hash, check_password_hash
from flask import session, request 
from app.database import get_db 

MAX_ATTEMPTS: int = 5 
LOCKOUT_SECONDS: int = 15 * 60


def authenticate(username: str, password: str) -> bool:
    """ Authenticates a user on login """
    db = get_db() 
    ip = request.remote_addr or "unknown"
    now = int(time.time())

    attempts = db.execute(
            "SELECT attempts, last_attempt FROM login_attempts WHERE ip = ?",
            (ip, )).fetchone()

    if attempts:
        elapsed = now - attempts["last_attempt"]

        if elapsed >= LOCKOUT_SECONDS:
            db.execute("DELETE FROM login_attempts WHERE ip = ?", (ip, ))
            db.commit()
        elif attempts["attempts"] >= MAX_ATTEMPTS:
            return False 

    user: dict = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
           ).fetchone()
    
    if user and check_password_hash(user["password"], password):
        session.clear()
        session["user_id"] = user["id"]
        session["username"] = user["username"]

        db.execute("DELETE FROM login_attempts WHERE ip = ?", (ip, ))
        db.commit()
        return True 

    if attempts and now-attempts["last_attempt"] < LOCKOUT_SECONDS:
        db.execute("""
            UPDATE login_attempts
            SET attempts = attempts + 1, last_attempt = ?
            WHERE ip = ? 
        """, (now, ip))
    else: 
        db.execute("""
            INSERT OR REPLACE INTO login_attempts (ip, attempts, last_attempt)
            VALUES (?, 1, ?)
        """, (ip, now))

    db.commit()
    return False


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
