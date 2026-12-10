from app.database import get_db 
from datetime import datetime


def get_published_projects() -> list:
    """Returns a list of all the projects currently publish from the database"""
    db = get_db()

    return db.execute("""
        SELECT name, slug, section, rank, languages, description 
        FROM projects 
        WHERE publish = 1 
        ORDER BY rank ASC
        """
    ).fetchall()


def get_project_by_slug(slug: str) -> list: 
    """Returns a row from the database for a project whose name matches the slug"""
    db = get_db()

    return db.execute("""
        SELECT * 
        FROM projects 
        WHERE slug = ? AND publish = 1
        """, (slug,)
    ).fetchone()


def format_last_updated(date: str) -> str:
    return datetime.strptime(date, "%Y-%m-%d").strftime("%d-%m-%Y")
