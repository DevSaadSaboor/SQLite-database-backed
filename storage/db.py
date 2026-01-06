import sqlite3
from pathlib import Path

# Path to your SQLite database file
# DB_PATH = Path('data/expneses.db')
DB_PATH = Path("data") / "expenses.db"

def get_connection() -> sqlite3.Connection:
    
    """
    Opens a connection to the SQLite database.
    Also enables foreign key rules (important in SQLite).
    """
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON;")
    # print("DB PATH:", DB_PATH.resolve())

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
        FOREIGN KEY (category_id)
            REFERENCES categories(id)
            ON DELETE RESTRICT
    );
    """)
    connection.commit()
    connection.close


   
