import sqlite3
import os

DB_NAME = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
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
            id_пользователя INTEGER,
            Балланс_карты REAL DEFAULT 0,
            Балланс_счета REAL DEFAULT 0,
            FOREIGN KEY (id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
    ''')

    cursor.execute('DROP VIEW IF EXISTS Балланс')
    cursor.execute('''
        CREATE VIEW Балланс AS
        SELECT p.Логин, k.Балланс_карты, k.Балланс_счета
        FROM Пользователи p
        JOIN Карты k ON p.id_пользователя = k.id_пользователя
    ''')

    # Insert dummy data if empty
    cursor.execute('SELECT count(*) FROM Пользователи')
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES ('89000000000', '1234', 'Иван')")
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, 10000, 50000)", (user_id,))

        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES ('89999999999', 'password', 'TestUser')")
        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, 2500.50, 100.0)", (user_id,))

        print("Initialized database with dummy data.")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
