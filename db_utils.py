import sqlite3
import os

DB_NAME = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not os.path.exists(DB_NAME):
        conn = get_db_connection()
        cursor = conn.cursor()

        # Create Tables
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
            FOREIGN KEY(id_пользователя) REFERENCES Пользователи(id_пользователя)
        )
        ''')

        # Create View
        cursor.execute('''
        CREATE VIEW IF NOT EXISTS Балланс AS
        SELECT
            p.Логин,
            k.Балланс_карты,
            k.Балланс_счета
        FROM Пользователи p
        JOIN Карты k ON p.id_пользователя = k.id_пользователя
        ''')

        # Insert Dummy Data if empty
        cursor.execute('SELECT count(*) FROM Пользователи')
        if cursor.fetchone()[0] == 0:
            cursor.execute('''
            INSERT INTO Пользователи (Телефон, Пароль, Логин)
            VALUES ('89000000000', '123', 'Иван И.')
            ''')
            user_id = cursor.lastrowid

            cursor.execute('''
            INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета)
            VALUES (?, 15000.0, 50000.0)
            ''', (user_id,))

        conn.commit()
        conn.close()

if __name__ == '__main__':
    init_db()
