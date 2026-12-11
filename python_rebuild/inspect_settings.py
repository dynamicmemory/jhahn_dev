from app import create_app 
from app.database import get_db 

app = create_app()

with app.app_context():
    db = get_db()
    rows = db.execute("""
        SELECT DISTINCT type, tag
        FROM settings 
        ORDER BY type, tag
        """).fetchall()

    for row in rows:
        print(dict(row))


