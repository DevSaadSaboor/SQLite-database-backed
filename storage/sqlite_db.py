import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent        # .../storage
PROJECT_DIR = BASE_DIR.parent                     # .../Expense_tracker
DB_PATH = PROJECT_DIR / "data" / "expenses.db"    # always same file

def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON;")
    return connection


def init_db() -> None:

    connection = get_connection()
    cur = connection.cursor()

    cur.execute(
        
    """
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL
    );
    """)
    cur.execute(

    """ 
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL,
        category_id INTEGER NOT NULL,
        note TEXT,
        date TEXT,
        FOREIGN KEY (category_id)
            REFERENCES categories(id)
            ON DELETE RESTRICT
    );
    """)
    connection.commit()
    connection.close()


   
