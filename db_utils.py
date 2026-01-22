import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database.
    Initializes the database if it doesn't exist.
    """
    if not os.path.exists(DB_NAME):
        initialize_db()
    return sqlite3.connect(DB_NAME)

def initialize_db():
    """Creates the database tables and inserts initial data."""
    conn = sqlite3.connect(DB_NAME)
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
            id_пользователя INTEGER NOT NULL,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    # Seed data
    cursor.execute("SELECT count(*) FROM Пользователи WHERE Телефон = '89999999999'")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES ('89999999999', '123456', 'TestUser')")
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, 10000, 5000)", (user_id,))
        print("Database initialized with seed data.")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    initialize_db()
