import sqlite3
import os

DB_PATH = 'database.db'

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create tables if not exist
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT,
            Пароль TEXT,
            Логин TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER,
            Балланс_карты REAL,
            Балланс_счета REAL,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')
    conn.commit()

    # Check if TestUser exists
    cursor.execute("SELECT * FROM Пользователи WHERE Логин = 'TestUser'")
    if not cursor.fetchone():
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES ('89999999999', '123456', 'TestUser')")
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, 2000.0, 50.0)", (user_id,))
        conn.commit()

    return conn
