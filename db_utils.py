import sqlite3
import os

DB_NAME = 'database.db'

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    if not os.path.exists(DB_NAME):
        conn = get_connection()
        cursor = conn.cursor()

        # Create table Пользователи
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Пользователи (
                id_пользователя INTEGER PRIMARY KEY AUTOINCREMENT,
                Телефон TEXT NOT NULL UNIQUE,
                Пароль TEXT NOT NULL,
                Логин TEXT NOT NULL
            )
        ''')

        # Create table Карты
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS Карты (
                id_карты INTEGER PRIMARY KEY AUTOINCREMENT,
                id_пользователя INTEGER,
                Балланс_карты REAL DEFAULT 0,
                Балланс_счета REAL DEFAULT 0,
                FOREIGN KEY (id_пользователя) REFERENCES Пользователи (id_пользователя)
            )
        ''')

        # Create View Балланс
        cursor.execute('DROP VIEW IF EXISTS Балланс')
        cursor.execute('''
            CREATE VIEW Балланс AS
            SELECT
                p.Логин,
                k.Балланс_карты,
                k.Балланс_счета
            FROM Пользователи p
            JOIN Карты k ON p.id_пользователя = k.id_пользователя
        ''')

        # Insert default user if not exists
        cursor.execute("SELECT * FROM Пользователи WHERE Телефон = '89999999999'")
        if not cursor.fetchone():
            cursor.execute("INSERT INTO Пользователи (Телефон, Пароль, Логин) VALUES (?, ?, ?)",
                           ('89999999999', '123456', 'TestUser'))
            user_id = cursor.lastrowid
            cursor.execute("INSERT INTO Карты (id_пользователя, Балланс_карты, Балланс_счета) VALUES (?, ?, ?)",
                           (user_id, 2000.0, 5000.0))

        conn.commit()
        conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized.")
