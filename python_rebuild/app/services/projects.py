from app.database import get_db 
from datetime import datetime



def get_all_projects() -> list:
    """ Returns a list of all projects"""
    db = get_db() 

    return db.execute("""
        SELECT * 
        FROM projects 
        ORDER BY rank ASC
        """
    ).fetchall()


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


def get_project_by_id(project_id: int) -> list: 
    """Returns a row from the project who matches the passed in project_id"""
    db = get_db()

    return db.execute(
        "SELECT * FROM projects WHERE id = ?", (project_id, )
    ).fetchone()


def format_last_updated(date: str) -> str:
    """Returns the timestamp for the last time a project was updated"""
    return datetime.strptime(date, "%Y-%m-%d").strftime("%d-%m-%Y")


# CMS FUNCTIONS 

def create_project(data) -> bool:
    """Creates a new project in the database"""
    db = get_db()

    db.execute(""" 
        INSERT INTO projects (name, slug, section, rank, languages, description, 
                              content, publish)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (data["name"], 
              data["slug"], 
              data["section"], 
              data["rank"],
              data["languages"], 
              data["description"], 
              data["content"], 
              data["publish"],)
    )

    # TODO need failure path
    db.commit()
    return True


def update_project(project_id: int, data) -> bool:
    db = get_db()

    db.execute("""
        UPDATE projects 
        SET name = ?, 
            slug = ?,
            section = ?,
            rank = ?,
            languages = ?,
            description = ?, 
            content = ?,
            publish = ?
        WHERE id = ?
    """, (data["name"], 
          data["slug"], 
          data["section"], 
          data["rank"],
          data["languages"], 
          data["description"], 
          data["content"], 
          data["publish"],
          project_id, )
    )

    # TODO need failure path
    db.commit()
    return True


def delete_project(project_id: int) -> bool:
    db = get_db()

    db.execute("DELETE FROM projects WHERE id = ?", (project_id,))

    # TODO need failure path 
    db.commit()
    return True
