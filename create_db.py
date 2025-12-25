import sqlite3
import os

def create_db():
    if os.path.exists('database.db'):
        os.remove('database.db')

    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    # Create Users table (Пользователи)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Пользователи (
            id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
            Телефон TEXT NOT NULL,
            Пароль TEXT NOT NULL,
            Логин TEXT NOT NULL
        )
    ''')

    # Create Balance table (Балланс)
    # Using 'Балланс' to match existing code logic
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Балланс (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Логин TEXT,
            Балланс_карты REAL,
            Балланс_счета REAL
        )
    ''')

    # Insert dummy data
    # User 1
    cursor.execute('''
        INSERT INTO Пользователи (Телефон, Пароль, Логин)
        VALUES ('89000000000', 'password', 'User')
    ''')

    cursor.execute('''
        INSERT INTO Балланс (Логин, Балланс_карты, Балланс_счета)
        VALUES ('User', 10000.0, 50000.0)
    ''')

    # User 2
    cursor.execute('''
        INSERT INTO Пользователи (Телефон, Пароль, Логин)
        VALUES ('89111111111', '123456', 'TestUser')
    ''')

    cursor.execute('''
        INSERT INTO Балланс (Логин, Балланс_карты, Балланс_счета)
        VALUES ('TestUser', 5000.0, 1000.0)
    ''')

    conn.commit()
    conn.close()
    print("Database created and initialized.")

if __name__ == '__main__':
    create_db()
