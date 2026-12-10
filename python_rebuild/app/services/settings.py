from app.database import get_db 


def get_all_settings() -> dict:
    """Load all site settings currently enable in the database"""
    db = get_db() 

    rows: list = db.execute("SELECT key, value FROM settings").fetchall()
    return {row["key"]: row["value"] for row in rows}
