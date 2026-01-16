import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Пользователи (
        id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
        Телефон TEXT UNIQUE,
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
        FOREIGN KEY(id_пользователя) REFERENCES Пользователи(id_пользователя)
    )
    ''')

    # Check if we need to insert test data
    cursor.execute('SELECT count(*) FROM Пользователи WHERE Телефон = ?', ('89999999999',))
    if cursor.fetchone()[0] == 0:
        cursor.execute('INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)',
                       ('89999999999', '123456', 'TestUser'))
        user_id = cursor.lastrowid
        cursor.execute('INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)',
                       (user_id, 10000.0, 50000.0))

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
