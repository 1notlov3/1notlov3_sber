import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    """Returns a connection to the SQLite database."""
    # Ensure the database is initialized before connecting
    if not os.path.exists(DB_NAME):
        initialize_db()
    return sqlite3.connect(DB_NAME)

def initialize_db():
    """Initializes the database with tables and default data if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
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
            Балланс_карты INTEGER DEFAULT 0,
            Балланс_счета INTEGER DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
        )
    ''')

    # Check if default user exists
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Логин = 'TestUser'")
    user = cursor.fetchone()

    if not user:
        # Insert default user
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid

        # Insert default card/account balance for the user
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 10000, 5000))
        print("Default user 'TestUser' created.")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    initialize_db()
