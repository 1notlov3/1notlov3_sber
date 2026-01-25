import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database, initializing it if necessary."""
    db_exists = os.path.exists(DB_NAME)
    conn = sqlite3.connect(DB_NAME)
    if not db_exists:
        initialize_db(conn)
    else:
        # Also check if tables exist, just in case the file exists but is empty
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Пользователи'")
        if not cursor.fetchone():
            initialize_db(conn)
    return conn

def initialize_db(conn):
    """Creates tables and inserts default data."""
    cursor = conn.cursor()

    # Create Пользователи table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL UNIQUE,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL UNIQUE
        )
    ''')

    # Create Карты table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER NOT NULL,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY(id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    # Check if default user exists
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser'")
    user = cursor.fetchone()

    if not user:
        # Insert default user
        cursor.execute('''
            INSERT INTO Пользователи (Телефон, Пароль, Логин)
            VALUES (?, ?, ?)
        ''', ('89999999999', '123456', 'TestUser'))

        user_id = cursor.lastrowid

        # Insert default card/account balance
        cursor.execute('''
            INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета)
            VALUES (?, ?, ?)
        ''', (user_id, 10000.0, 10000.0))

        print("Default user and card created.")

    conn.commit()

if __name__ == "__main__":
    conn = get_connection()
    conn.close()
    print("Database initialized.")
