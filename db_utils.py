import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL UNIQUE,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Карты (
            id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
            id_пользователя INTEGER,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
        )
    ''')

    # Create View
    cursor.execute('DROP VIEW IF EXISTS Балланс')
    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT k.Балланс_карты, k.Балланс_счета, p.Логин
        FROM Карты k
        JOIN Пользователи p ON k.id_пользователя = p.id_пользователя
    ''')

    conn.commit()
    conn.close()
    create_default_user()

def create_default_user():
    conn = get_connection()
    cursor = conn.cursor()

    phone = '89999999999'
    password = '123456'
    login = 'TestUser'

    # Check if user exists
    cursor.execute('SELECT id_пользователя FROM Пользователи WHERE Телефон = ?', (phone,))
    user = cursor.fetchone()

    if not user:
        cursor.execute('INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)', (phone, password, login))
        user_id = cursor.lastrowid
        # Create a card for the user with some initial balance
        cursor.execute('INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)', (user_id, 5000.0, 10000.0))
        print(f"Default user created: {login} ({phone})")
    else:
        print(f"Default user already exists: {login} ({phone})")

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
