from app.database import get_db 


def get_all_settings() -> dict:
    """Load all site settings currently enable in the database"""
    db = get_db() 

    rows: list = db.execute("SELECT key, value FROM settings").fetchall()
    return {row["key"]: row["value"] for row in rows}


def get_all_setting_records():
    db = get_db() 
    return db.execute("""
        SELECT id, key, value, type, tag 
        FROM settings 
        ORDER BY type, tag, id 
        """).fetchall()


def get_setting_by_id(setting_id: int):
    db = get_db()

    return db.execute("SELECT * FROM settings WHERE id = ?", (setting_id, )).fetchone()


def create_setting(data):
    db = get_db() 

    db.execute("""
        INSERT INTO settings (key, value, type, tag)
        VALUE (? , ?, ?, ?)
        """, (data["key"], 
              data["value"],
              data["type"],
              data["tag"]
        ))

    db.commit()


def update_setting_by_id(setting_id: int, data) -> bool:
    db = get_db() 

    db.execute("""
        UPDATE settings 
        SET key = ?, value = ?, type = ?, tag = ? 
        WHERE id = ?
        """, (data["key"],
              data["value"],
              data["type"],
              data["tag"], 
              setting_id,)
    )

    # TODO make failure path
    db.commit()
    return True


def delete_setting(setting_id: int) -> bool:
    db = get_db() 

    db.execute("DELETE FROM settings WHERE id = ?", (setting_id, ))

    # TODO make failure path
    db.commit()
    return True
