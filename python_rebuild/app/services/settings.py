from app.database import get_db 


def get_all_settings() -> dict:
    """Load all site settings currently enable in the database"""
    db = get_db() 

    rows: list = db.execute("SELECT key, value FROM settings").fetchall()
    return {row["key"]: row["value"] for row in rows}


def get_settings_by_group(group) -> list:
    db = get_db() 

    return db.execute(
            "SELECT * FROM settings WHERE 'group' = ? ORDER BY id", 
            (group, )
    ).fetchall()


def update_settings(key, val) -> bool:
    db = get_db() 

    db.execute("UPDATE settings SET val = ? WHERE key = ?", (val, key,)
    )

    # TODO make failure path
    db.commit()
    return True


