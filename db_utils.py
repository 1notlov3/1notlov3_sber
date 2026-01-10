import sqlite3
import os
from pathlib import Path

DB_NAME = 'database.db'

def get_db_path():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_NAME)

def init_db():
    db_path = get_db_path()

    # Check if database already exists
    if os.path.exists(db_path):
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create tables
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Пользователи (
        id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
        Телефон TEXT UNIQUE NOT NULL,
        Пароль TEXT NOT NULL,
        Логин TEXT NOT NULL
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Карты (
        id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
        id_пользователя INTEGER,
        Балланс_карты REAL DEFAULT 0.0,
        Балланс_счета REAL DEFAULT 0.0,
        FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
    )
    ''')

    # Create view
    cursor.execute('''
    CREATE VIEW IF NOT EXISTS Балланс AS
    SELECT
        u.Логин,
        k.Балланс_карты,
        k.Балланс_счета,
        u.Телефон
    FROM Пользователи u
    LEFT JOIN Карты k ON u.id_пользователя = k.id_пользователя
    ''')

    # Insert default user
    cursor.execute("INSERT OR IGNORE INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                   ('89999999999', '123456', 'TestUser'))

    # Get user id
    cursor.execute("SELECT id_пользователя FROM Пользователи WHERE Телефон = ?", ('89999999999',))
    user_id = cursor.fetchone()[0]

    # Insert default card
    cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                   (user_id, 2000.0, 0.0))

    conn.commit()
    conn.close()

def get_connection():
    db_path = get_db_path()
    if not os.path.exists(db_path):
        init_db()
    return sqlite3.connect(db_path)
