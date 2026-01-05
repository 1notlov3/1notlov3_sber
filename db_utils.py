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

        # Create Пользователи table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Пользователи (
                id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
                Телефон TEXT NOT NULL UNIQUE,
                Пароль TEXT NOT NULL,
                Логин TEXT NOT NULL
            )
        ''')

        # Create Карты table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Карты (
                id_пользователя INTEGER,
                Балланс_карты INTEGER DEFAULT 0,
                Балланс_счета INTEGER DEFAULT 0,
                FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
            )
        ''')

        # Create View Балланс
        cursor.execute('''
            CREATE VIEW IF NOT EXISTS Балланс AS
            SELECT
                u.id_пользователя,
                u.Телефон,
                u.Логин,
                k.Балланс_карты,
                k.Балланс_счета,
                (k.Балланс_карты + k.Балланс_счета) as Общий_баланс
            FROM Пользователи u
            LEFT JOIN Карты k ON u.id_пользователя = k.id_пользователя
        ''')

        # Insert dummy data
        cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                       ('89999999999', '123456', 'TestUser'))

        user_id = cursor.lastrowid
        cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                       (user_id, 10000, 5000))

        conn.commit()
        conn.close()

if __name__ == '__main__':
    init_db()
