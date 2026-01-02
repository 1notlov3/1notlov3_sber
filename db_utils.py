import sqlite3
import os
import sys

# Define database path
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.db')

def get_connection():
    """Establishes a connection to the SQLite database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row  # Access columns by name
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database: {e}")
        return None

def initialize_db():
    """Creates tables and populates with dummy data if they don't exist."""
    conn = get_connection()
    if conn:
        cursor = conn.cursor()

        # Create 'Пользователи' table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Пользователи (
                id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
                Телефон TEXT UNIQUE NOT NULL,
                Пароль TEXT NOT NULL,
                Логин TEXT NOT NULL
            )
        ''')

        # Create 'Карты' table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Карты (
                id_пользователя INTEGER,
                Балланс_карты REAL DEFAULT 0.0,
                Балланс_счета REAL DEFAULT 0.0,
                FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
            )
        ''')

        # Create 'Балланс' view (simulated as it aggregates data)
        # We can create a view in SQLite
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS Балланс AS
            SELECT
                u.Логин,
                c.Балланс_карты,
                c.Балланс_счета
            FROM Пользователи u
            JOIN Карты c ON u.id_пользователя = c.id_пользователя
        ''')

        # Insert dummy data if empty
        cursor.execute("SELECT COUNT(*) FROM Пользователи")
        if cursor.fetchone()[0] == 0:
            cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                           ('89000000000', '12345', 'User'))
            user_id = cursor.lastrowid
            cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                           (user_id, 2000.0, 50.0))

            cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                           ('89999999999', 'password', 'TestUser'))
            user_id = cursor.lastrowid
            cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                           (user_id, 5000.0, 1000.0))

            print("Dummy data inserted.")

        conn.commit()
        conn.close()

# Initialize DB on import (or explicitly called)
initialize_db()
