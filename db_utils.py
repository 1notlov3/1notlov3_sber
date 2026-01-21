import sqlite3
import os
import sys

DB_NAME = "database.db"

def init_db():
    """Initializes the SQLite database with required tables and data if it doesn't exist."""

    # If database file does not exist, we need to create it and populate it
    db_exists = os.path.exists(DB_NAME)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    if not db_exists:
        print("Creating database and tables...")
        # Create Tables
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Пользователи (
                id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
                Телефон TEXT NOT NULL UNIQUE,
                Пароль TEXT NOT NULL,
                Логин TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Карты (
                id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
                id_пользователя INTEGER NOT NULL,
                Балланс_карты INTEGER DEFAULT 0,
                Балланс_счета INTEGER DEFAULT 0,
                FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
            )
        """)

        # Insert Default Data
        # Default user as per memory: Login 'TestUser', Phone '89999999999', Password '123456'
        try:
            cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                           ('89999999999', '123456', 'TestUser'))

            # Get the user id
            user_id = cursor.lastrowid

            # Insert default card info
            # The memory doesn't specify default balance, but let's assume some values for functionality
            cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                           (user_id, 10000, 5000))

            print("Default data inserted.")
        except sqlite3.IntegrityError:
            print("Default data already exists.")

        conn.commit()

    conn.close()

def get_connection():
    """Returns a connection to the SQLite database."""
    if not os.path.exists(DB_NAME):
        init_db()
    return sqlite3.connect(DB_NAME)

if __name__ == "__main__":
    init_db()
