import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database."""
    return sqlite3.connect(DB_NAME)

def initialize_db():
    """Creates tables if they don't exist."""
    conn = get_connection()
    cursor = conn.cursor()

    # Create Пользователи table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Пользователи (
        id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
        Телефон TEXT NOT NULL UNIQUE,
        Пароль TEXT NOT NULL,
        Логин TEXT NOT NULL
    )
    ''')

    # Create Карты table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Карты (
        id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
        id_пользователя INTEGER,
        Балланс_карты REAL DEFAULT 0,
        Балланс_счета REAL DEFAULT 0,
        FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
    )
    ''')

    conn.commit()
    conn.close()

def populate_db():
    """Populates the database with initial test data if empty."""
    conn = get_connection()
    cursor = conn.cursor()

    # Check if user 'TestUser' exists
    cursor.execute("SELECT * FROM Пользователи WHERE Логин = 'TestUser'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid

        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 10000.0, 5000.0))
        print("Test user created.")
    else:
        print("Test user already exists.")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    initialize_db()
    populate_db()
