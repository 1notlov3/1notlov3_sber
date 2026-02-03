import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Пользователи
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Пользователи (
        id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
        Телефон TEXT NOT NULL UNIQUE,
        Пароль TEXT NOT NULL,
        Логин TEXT NOT NULL
    )
    ''')

    # Карты
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Карты (
        id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
        id_пользователя INTEGER,
        Балланс_карты REAL DEFAULT 0.0,
        Балланс_счета REAL DEFAULT 0.0,
        FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
    )
    ''')

    # Default user
    cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid
        # Default balance
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 2000.0, 50.0))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    create_db()
