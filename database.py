import json
import sqlite3
from pathlib import Path

# Get project root
BASE_DIR = Path(__file__).resolve().parent

# Database folder
DATABASE_DIR = BASE_DIR / "database"

# Create folder if it doesn't exist
DATABASE_DIR.mkdir(exist_ok=True)

# Database file
DB_PATH = DATABASE_DIR / "resumes.db"


def connect_db():
    return sqlite3.connect(DB_PATH)


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        skills TEXT,
        education TEXT,
        experience TEXT,
        json_data TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_resume(data):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        """
    INSERT INTO resumes
    (name, email, phone, skills, education, experience, json_data)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
        (
            data.get("name", ""),
            data.get("email", ""),
            data.get("phone", ""),
            ", ".join(data.get("skills", [])),
            json.dumps(data.get("education", [])),
            json.dumps(data.get("experience", [])),
            json.dumps(data),
        ),
    )

    conn.commit()
    conn.close()


def get_all_resumes():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, name, email, phone, skills
    FROM resumes
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_resume_by_id(resume_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT json_data FROM resumes WHERE id = ?", (resume_id,))

    row = cursor.fetchone()

    conn.close()

    if row:
        return json.loads(row[0])

    return None


if __name__ == "__main__":
    create_table()
    print(f"Database created successfully at:\n{DB_PATH}")
