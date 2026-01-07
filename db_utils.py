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
                FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
            )
        ''')

        # Create view
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS Балланс AS
            SELECT
                p.Логин,
                k.Балланс_карты,
                k.Балланс_счета
            FROM Пользователи p
            JOIN Карты k ON p.id_пользователя = k.id_пользователя
        ''')

        # Add default user
        cursor.execute('''
            INSERT INTO Пользователи (Телефон, Пароль, Логин)
            VALUES (?, ?, ?)
        ''', ('89999999999', '123456', 'TestUser'))

        user_id = cursor.lastrowid

        cursor.execute('''
            INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета)
            VALUES (?, ?, ?)
        ''', (user_id, 10000.0, 50000.0))

        conn.commit()
        conn.close()
        print("Database initialized.")

if __name__ == "__main__":
    init_db()
